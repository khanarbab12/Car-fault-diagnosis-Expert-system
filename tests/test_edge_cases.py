"""Regression tests for validation, state isolation, ranking and safety edge cases."""

import csv
import math
import os

import pytest

import engine  # noqa: F401
from engine.conflict_resolution import FiredRule, combine_confidences, compute_confidence, rank_diagnoses
from engine.expert_engine import CarFaultExpertEngine
from engine.rule_engine import NegatedPattern
from engine.safety import get_safety_alerts
from explanation.explainer import format_result
from knowledge_base.diagnoses import NO_DIAGNOSIS
from knowledge_base.facts import ASSERTION_KIND, OBSERVATION, SYMPTOM

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_normalizes_case_whitespace_and_deduplicates_assertions():
    expert = CarFaultExpertEngine()
    ranked = expert.run_diagnosis([" ENG_CRANKS_NO_START ", "eng_cranks_no_start", "  "])
    assert expert.asserted == ["eng_cranks_no_start"]
    assert expert.fired_rule_ids() == ["RFB"]
    assert ranked[0].code == NO_DIAGNOSIS


def test_accepts_generator_input():
    expert = CarFaultExpertEngine()
    values = (value for value in ["fue_long_crank", "fue_no_pump_prime", "fue_no_injector_pulse"])
    ranked = expert.run_diagnosis(values)
    assert ranked[0].code == "FUE_FUEL_DELIVERY_FAILURE"


@pytest.mark.parametrize("bad_input", [None, "eng_ticking", b"eng_ticking", 123])
def test_rejects_non_iterable_or_scalar_string_input(bad_input):
    with pytest.raises(TypeError):
        CarFaultExpertEngine().run_diagnosis(bad_input)


def test_rejects_non_string_items():
    with pytest.raises(TypeError, match="must be strings"):
        CarFaultExpertEngine().run_diagnosis(["eng_ticking", None])


def test_invalid_batch_does_not_partially_change_existing_results():
    expert = CarFaultExpertEngine()
    expert.run_diagnosis(["eng_ticking"])
    old_ids = expert.fired_rule_ids()
    old_asserted = list(expert.asserted)
    with pytest.raises(ValueError, match="not_a_real_assertion"):
        expert.run_diagnosis(["bat_slow_crank", "not_a_real_assertion"])
    assert expert.fired_rule_ids() == old_ids
    assert expert.asserted == old_asserted


def test_assert_symptoms_validates_entire_batch_before_declaring_any_fact():
    expert = CarFaultExpertEngine()
    with pytest.raises(ValueError):
        expert.assert_symptoms(["eng_ticking", "invalid_name"])
    assert expert.asserted == []
    assert expert._facts == []


def test_reset_clears_working_memory_and_public_state():
    expert = CarFaultExpertEngine()
    expert.run_diagnosis(["eng_ticking"])
    assert expert.asserted
    expert.reset()
    assert expert.asserted == []
    assert expert.fired_rules == []
    assert expert._facts == []


def test_two_diagnoses_do_not_leak_facts_or_fired_rules():
    expert = CarFaultExpertEngine()
    first = expert.run_diagnosis(["fue_long_crank", "fue_no_pump_prime", "fue_no_injector_pulse"])
    assert first[0].code == "FUE_FUEL_DELIVERY_FAILURE"
    second = expert.run_diagnosis(["eng_ticking"])
    assert second[0].code == NO_DIAGNOSIS
    assert expert.fired_rule_ids() == ["RFB"]
    assert expert.asserted == ["eng_ticking"]


def test_direct_fact_assertion_does_not_declare_duplicates():
    expert = CarFaultExpertEngine()
    expert.assert_symptoms(["eng_ticking", "eng_ticking"])
    assert expert.asserted == ["eng_ticking"]
    assert len(expert._facts) == 1


def test_rule_fallback_is_registered_and_negative_rule_runs_last():
    expert = CarFaultExpertEngine()
    rules = expert.get_rules()
    assert len(rules) == 101
    fallback = next(rule for rule in rules if rule.name == "rfb_no_diagnosis_found")
    assert any(isinstance(pattern, NegatedPattern) for pattern in fallback.patterns)
    assert expert.run_diagnosis([])[0].code == NO_DIAGNOSIS
    assert expert.fired_rule_ids() == ["RFB"]


def test_runtime_rules_match_catalog_conditions_and_salience():
    with open(os.path.join(ROOT, "data", "rule_catalog.csv"), newline="", encoding="utf-8") as handle:
        catalog = {row["rule_id"]: row for row in csv.DictReader(handle)}
    expert = CarFaultExpertEngine()
    runtime = {}
    for rule in expert.get_rules():
        if rule.name == "rfb_no_diagnosis_found":
            continue
        rule_id = "R" + rule.name[1:4]
        runtime[rule_id] = rule
    assert set(runtime) == set(catalog)
    for rule_id, rule in runtime.items():
        row = catalog[rule_id]
        assert rule.salience == int(row["salience"])
        conditions = [pattern["name"] for pattern in rule.patterns]
        assert conditions == row["if_conditions"].split(" AND ")
        for pattern in rule.patterns:
            expected = SYMPTOM if ASSERTION_KIND[pattern["name"]] == "symptom" else OBSERVATION
            assert type(pattern).__name__ == expected.title()


def test_compute_confidence_rejects_invalid_counts_and_salience():
    with pytest.raises(ValueError):
        compute_confidence(-1, 50)
    with pytest.raises(ValueError):
        compute_confidence(True, 50)
    with pytest.raises(ValueError):
        compute_confidence(2, 1.5)


@pytest.mark.parametrize("value", [float("nan"), float("inf"), -0.1, 1.1, True, "0.5"])
def test_combine_confidences_rejects_invalid_values(value):
    with pytest.raises((TypeError, ValueError)):
        combine_confidences([0.5, value])


def test_combine_confidences_empty_input_is_zero():
    assert combine_confidences([]) == 0.0


def test_ranker_rejects_unknown_diagnosis_codes():
    bad = FiredRule("R999", "NOT_A_DIAGNOSIS", 10, ("eng_ticking",), 0.5)
    with pytest.raises(ValueError, match="Unknown diagnosis code"):
        rank_diagnoses([bad])


def test_safety_warnings_fire_even_when_no_diagnostic_rule_matches():
    expert = CarFaultExpertEngine()
    ranked = expert.run_diagnosis(["exh_fumes_cabin"])
    assert ranked[0].code == NO_DIAGNOSIS
    report = format_result(ranked, expert.fired_rules, assertions=expert.asserted)
    assert "EXHAUST_IN_CABIN" in report
    assert "carbon monoxide" in report.lower()


@pytest.mark.parametrize(
    "assertion,alert_code",
    [
        ("eng_oil_light", "STOP_ENGINE_OIL_PRESSURE"),
        ("coo_steam_hood", "STOP_ENGINE_OVERHEATING"),
        ("brk_pedal_sinks", "BRAKE_SYSTEM_UNSAFE"),
        ("fue_line_leak", "FUEL_LEAK_OR_FUMES"),
        ("ele_plastic_smell", "ELECTRICAL_OR_BATTERY_HEAT"),
        ("sus_wheel_wobble", "WHEEL_OR_STEERING_INTEGRITY"),
        ("exh_glowing", "CATALYST_EXTREME_HEAT"),
    ],
)
def test_each_major_safety_condition_has_a_warning(assertion, alert_code):
    alerts = get_safety_alerts([assertion])
    assert alert_code in {alert.code for alert in alerts}


def test_safety_alerts_are_deduplicated_and_accept_generators():
    alerts = get_safety_alerts(value for value in ["eng_oil_light", "eng_oil_pressure_low"])
    assert [alert.code for alert in alerts].count("STOP_ENGINE_OIL_PRESSURE") == 1


def test_safety_alerts_reject_a_single_string():
    with pytest.raises(TypeError):
        get_safety_alerts("eng_oil_light")


def test_format_result_handles_empty_ranked_list_and_no_selected_inputs():
    result = format_result([], [], assertions=[])
    assert "NO DIAGNOSIS RESULT AVAILABLE" in result
    fallback = CarFaultExpertEngine()
    ranked = fallback.run_diagnosis([])
    report = format_result(ranked, fallback.fired_rules, assertions=[])
    assert "no symptoms or inspection findings were selected" in report.lower()


def test_format_result_accepts_generator_assertions_without_consuming_them_early():
    expert = CarFaultExpertEngine()
    ranked = expert.run_diagnosis(["eng_oil_light"])
    report = format_result(ranked, expert.fired_rules, assertions=(v for v in expert.asserted))
    assert "STOP_ENGINE_OIL_PRESSURE" in report


def test_output_describes_score_as_heuristic_not_probability():
    expert = CarFaultExpertEngine()
    ranked = expert.run_diagnosis(["bat_slow_crank", "bat_old", "bat_load_test_fail", "bat_voltage_low_off"])
    report = format_result(ranked, expert.fired_rules, assertions=expert.asserted)
    assert "not a measured probability" in report
    assert "Rule-match score" in report


def test_empty_cli_argument_is_an_explicit_empty_diagnosis_not_interactive_prompt():
    import contextlib
    import io
    import main as main_module

    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        code = main_module.main(["--symptoms", "  , , "])
    assert code == 0
    assert "No diagnosis found" in output.getvalue()
    assert "MOST LIKELY FAULT" in output.getvalue()


def test_cli_rejects_unknown_assertions_with_exit_code_two():
    import contextlib
    import io
    import main as main_module

    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        code = main_module.main(["--symptoms", "eng_ticking,not_a_real_assertion"])
    assert code == 2
    assert "Input error" in output.getvalue()


def test_cli_smoke_test_from_module_entry_point():
    import subprocess
    import sys

    completed = subprocess.run(
        [sys.executable, "main.py", "--symptoms", "fue_long_crank,fue_no_pump_prime,fue_no_injector_pulse"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    assert completed.returncode == 0, completed.stderr
    assert "MOST LIKELY FAULT: No fuel delivery" in completed.stdout
