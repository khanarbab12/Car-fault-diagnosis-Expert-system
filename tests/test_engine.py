"""Engine-level tests: JSON test cases, fallback, ranking, explanation, CLI and main."""

import contextlib
import io
import json
import os

import pytest

import engine  # noqa: F401  (compatibility patch)
import main as main_module
from engine.conflict_resolution import combine_confidences, compute_confidence
from engine.expert_engine import CarFaultExpertEngine
from explanation.explainer import explain_diagnosis
from interface.cli import run_cli
from knowledge_base.diagnoses import NO_DIAGNOSIS
from knowledge_base.facts import ASSERTIONS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(ROOT, "tests", "test_cases.json"), encoding="utf-8") as handle:
    CASES = json.load(handle)

ENGINE = CarFaultExpertEngine()


def test_at_least_22_test_cases_with_required_fields():
    assert len(CASES) >= 22
    for case in CASES:
        assert {"case_id", "description", "symptoms", "expected_diagnosis"} <= set(case)
    assert len({case["case_id"] for case in CASES}) == len(CASES)


@pytest.mark.parametrize("case", CASES, ids=[c["case_id"] for c in CASES])
def test_case_gives_expected_top_diagnosis(case):
    ranked = ENGINE.run_diagnosis(case["symptoms"])
    assert ranked[0].code == case["expected_diagnosis"], case["description"]
    codes = [d.code for d in ranked]
    for extra in case.get("also_expected", []):
        assert extra in codes


# ----------------------------------------------------------------- fallback behaviour
def test_no_symptoms_gives_fallback_diagnosis():
    ranked = ENGINE.run_diagnosis([])
    assert [d.code for d in ranked] == [NO_DIAGNOSIS]
    assert ENGINE.fired_rule_ids() == ["RFB"]


def test_unmatched_symptoms_give_fallback_and_no_specific_rule_fires():
    ranked = ENGINE.run_diagnosis(["eng_ticking", "bat_dim_headlights"])
    assert ranked[0].code == NO_DIAGNOSIS
    assert ENGINE.fired_rule_ids() == ["RFB"]


def test_fallback_does_not_fire_when_a_specific_rule_fires():
    ENGINE.run_diagnosis(CASES[0]["symptoms"])
    assert "RFB" not in ENGINE.fired_rule_ids()


def test_unknown_assertion_is_rejected():
    with pytest.raises(ValueError):
        ENGINE.run_diagnosis(["not_a_real_symptom"])


# ----------------------------------------------------------------- conflict resolution
def test_confidence_formulas():
    assert compute_confidence(3, 50) == 0.8
    assert compute_confidence(0, -1000) == 0.0
    assert compute_confidence(5, 100) == 0.98
    assert combine_confidences([0.8, 0.5]) == 0.9


def test_stronger_rule_ranks_first_when_two_rules_fire():
    union = [
        "eng_blue_smoke", "eng_oil_consumption", "eng_compression_low_all", "eng_low_power",  # R002
        "eng_high_fuel_use", "eng_rough_idle",  # completes R011
    ]
    ranked = ENGINE.run_diagnosis(union)
    assert [d.code for d in ranked[:2]] == ["ENG_PISTON_RING_WEAR", "ENG_WORN_ENGINE"]
    assert ranked[0].confidence > ranked[1].confidence


def test_ranks_are_consecutive_from_one():
    ranked = ENGINE.run_diagnosis(CASES[-1]["symptoms"])
    assert [d.rank for d in ranked] == list(range(1, len(ranked) + 1))


# ----------------------------------------------------------------- explanation facility
def test_explanation_lists_fired_rule_and_its_conditions():
    case = next(c for c in CASES if c["expected_diagnosis"] == "BAT_ALTERNATOR_FAILURE" and "also_expected" not in c)
    ranked = ENGINE.run_diagnosis(case["symptoms"])
    text = explain_diagnosis(ranked[0], ENGINE.fired_rules, ranked)
    assert "R019" in text
    assert "Battery warning light" in text  # plain-language text of a satisfied condition
    assert "No alternator output" in text
    assert "[observation]" in text and "[symptom]" in text


def test_explanation_for_fallback_mentions_rfb():
    ranked = ENGINE.run_diagnosis([])
    assert "RFB" in explain_diagnosis(ranked[0], ENGINE.fired_rules)


# ----------------------------------------------------------------- interface layer
def _scripted(answers):
    queue = list(answers)

    def fake_input(prompt=""):
        if not queue:
            raise EOFError
        return queue.pop(0)

    return fake_input


def test_cli_full_flow_diagnoses_weak_battery():
    needed = {"bat_slow_crank", "bat_old", "bat_load_test_fail", "bat_voltage_low_off"}
    answers = ["2"]  # subsystem 2 = Battery & Charging
    answers += ["y" if value in needed else "n" for value in ASSERTIONS["battery"]]
    answers += ["n"]  # do not diagnose another problem
    lines = []
    ranked = run_cli(input_fn=_scripted(answers), output_fn=lines.append)
    output = "\n".join(lines)
    assert ranked[0].code == "BAT_WEAK_OLD_BATTERY"
    assert "MOST LIKELY FAULT: Weak, aged battery" in output
    assert "Rule R016 fired" in output


def test_cli_quit_early_still_reports_a_result():
    lines = []
    ranked = run_cli(input_fn=_scripted(["1", "q", "n"]), output_fn=lines.append)
    assert ranked[0].code == NO_DIAGNOSIS
    assert "No diagnosis found" in "\n".join(lines)


def test_cli_quit_at_menu():
    lines = []
    assert run_cli(input_fn=_scripted(["q"]), output_fn=lines.append) is None


def test_main_symptoms_option_prints_diagnosis():
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        code = main_module.main(["--symptoms", "fue_long_crank,fue_no_pump_prime,fue_no_injector_pulse"])
    assert code == 0
    assert "No fuel delivery" in buffer.getvalue()


def test_main_rejects_unknown_symptom():
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        code = main_module.main(["--symptoms", "banana"])
    assert code == 2
