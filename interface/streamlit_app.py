"""Streamlit web interface.

Run from the project root:
    streamlit run interface/streamlit_app.py
"""

import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

import streamlit as st

from engine.expert_engine import CarFaultExpertEngine
from engine.safety import get_safety_alerts
from explanation.explainer import explain_diagnosis
from interface.questions import get_question
from knowledge_base.diagnoses import NO_DIAGNOSIS
from knowledge_base.facts import ALL_ASSERTIONS, ASSERTION_KIND, ASSERTIONS, CATEGORY_LABELS

st.set_page_config(page_title="Car Fault Diagnosis Expert System", page_icon="🔧", layout="wide")

CASES_PATH = os.path.join(ROOT, "tests", "test_cases.json")
try:
    with open(CASES_PATH, encoding="utf-8") as handle:
        case_rows = json.load(handle)
    CASES = {case["case_id"]: case for case in case_rows}
    if len(CASES) != len(case_rows):
        raise ValueError("Duplicate case_id values in tests/test_cases.json")
except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
    st.error(f"Could not load example cases: {error}")
    CASES = {}

if "engine" not in st.session_state:
    st.session_state.engine = CarFaultExpertEngine()
if "result" not in st.session_state:
    st.session_state.result = None
if "example" not in st.session_state:
    st.session_state.example = "(none)"


def _key(value):
    return "chk_" + value


def clear_all():
    for value in ALL_ASSERTIONS:
        st.session_state[_key(value)] = False
    st.session_state.result = None
    st.session_state.example = "(none)"


def load_example():
    case_id = st.session_state.example
    for value in ALL_ASSERTIONS:
        st.session_state[_key(value)] = False
    st.session_state.result = None
    case = CASES.get(case_id)
    if case:
        unknown = [name for name in case.get("symptoms", []) if name not in ALL_ASSERTIONS]
        if unknown:
            st.session_state.result = {"error": "Example contains unknown assertions: " + ", ".join(unknown)}
            return
        for value in case.get("symptoms", []):
            st.session_state[_key(value)] = True


def selected_assertions():
    return [value for value in ALL_ASSERTIONS if st.session_state.get(_key(value), False)]


def diagnose():
    chosen = selected_assertions()
    try:
        ranked = st.session_state.engine.run_diagnosis(chosen)
        st.session_state.result = {
            "ranked": ranked,
            "fired": list(st.session_state.engine.fired_rules),
            "assertions": chosen,
            "count": len(chosen),
        }
    except (TypeError, ValueError, RuntimeError) as error:
        st.session_state.result = {"error": str(error)}


st.title("🔧 Car Fault Diagnosis Expert System")
st.caption(
    "100 rules across 300 symptoms and inspection findings in 10 subsystems. "
    "This is a rule-based aid, not a substitute for a mechanic or a physical inspection."
)

with st.sidebar:
    st.header("Controls")
    st.metric("Items selected", len(selected_assertions()))
    st.button("Diagnose", type="primary", use_container_width=True, on_click=diagnose)
    st.button("Clear all", use_container_width=True, on_click=clear_all)
    st.divider()
    if CASES:
        st.selectbox(
            "Load an example case",
            ["(none)"] + list(CASES),
            key="example",
            on_change=load_example,
            format_func=lambda cid: cid if cid == "(none)" else f"{cid}: {CASES[cid].get('expected_diagnosis', 'Example')}",
        )
        st.caption("Examples are loaded from tests/test_cases.json.")

left, right = st.columns([3, 2], gap="large")

with left:
    search = st.text_input("Search symptoms or checks", placeholder="e.g. overheating, brake pedal, battery")
    search = search.strip().casefold()
    tabs = st.tabs([CATEGORY_LABELS[key] for key in ASSERTIONS])
    for tab, (category, values) in zip(tabs, ASSERTIONS.items()):
        with tab:
            matches = [
                value for value in values
                if not search or search in get_question(value).casefold() or search in value.casefold()
            ]
            if not matches:
                st.info("No matching items in this subsystem.")
            for value in matches:
                tag = "Symptom" if ASSERTION_KIND[value] == "symptom" else "Check / test finding"
                st.checkbox(f"**{tag}:** {get_question(value)}", key=_key(value))

with right:
    st.subheader("Diagnosis")
    result = st.session_state.result
    if result is None:
        st.info("Select the symptoms and findings that apply, then press **Diagnose**.")
    elif "error" in result:
        st.error(result["error"])
    else:
        chosen = result["assertions"]
        alerts = get_safety_alerts(chosen)
        for alert in alerts:
            st.error(f"**SAFETY — {alert.title}**\n\n{alert.instruction}")

        ranked, fired = result["ranked"], result["fired"]
        if result["count"] == 0:
            st.warning("No symptoms or checks were selected. The result below is the no-match fallback, not an assessment of the vehicle.")
        top = ranked[0]
        message = f"**{top.name}**"
        if top.code == NO_DIAGNOSIS:
            st.info(message)
        elif top.severity in ("critical", "high"):
            st.error(message)
        elif top.severity == "medium":
            st.warning(message)
        else:
            st.success(message)

        col1, col2, col3 = st.columns(3)
        col1.metric("Rule-match score", f"{top.confidence:.0%}")
        col2.metric("Severity", top.severity.title())
        col3.metric("Rules fired", len([f for f in fired if f.diagnosis_code == top.code]))
        st.caption("Rule-match score is a heuristic for ranking matches, not a statistical probability.")

        st.markdown("**Advice**")
        st.write(top.advice)

        with st.expander("Why this diagnosis? (explanation)", expanded=True):
            st.code(explain_diagnosis(top, fired, ranked), language=None)

        others = [diagnosis for diagnosis in ranked[1:] if diagnosis.code != NO_DIAGNOSIS]
        if others:
            st.markdown("**Other possible faults**")
            for diagnosis in others[:5]:
                with st.expander(f"{diagnosis.rank}. {diagnosis.name} ({diagnosis.confidence:.0%} heuristic score, {diagnosis.severity})"):
                    st.write(diagnosis.advice)
                    st.caption("Rules: " + ", ".join(diagnosis.rule_ids))
