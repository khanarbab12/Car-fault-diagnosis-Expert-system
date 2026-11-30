"""Rule-level tests: the catalogs, every one of the 100 rules, and every rule group."""

import csv
import os

import pytest

import engine  # noqa: F401  (compatibility patch)
from engine.expert_engine import CarFaultExpertEngine
from interface.questions import QUESTIONS
from knowledge_base.diagnoses import DIAGNOSES
from knowledge_base.facts import ALL_ASSERTIONS, ASSERTIONS
from knowledge_base.rules import RULE_GROUPS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXPECTED_GROUP_COUNTS = {
    "engine": 15, "battery": 10, "fuel_system": 10, "ignition": 10, "cooling": 10,
    "brake": 10, "transmission": 10, "electrical": 10, "exhaust": 8, "suspension": 7,
}


def _read_csv(name):
    with open(os.path.join(ROOT, "data", name), newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


RULES = _read_csv("rule_catalog.csv")
ASSERTION_ROWS = _read_csv("assertion_catalog.csv")
ENGINE = CarFaultExpertEngine()  # reused; run_diagnosis() resets it every time


def _conditions(rule):
    return rule["if_conditions"].split(" AND ")


# ----------------------------------------------------------------- catalogs and counts
def test_rule_catalog_has_100_unique_rules():
    assert len(RULES) == 100
    assert [r["rule_id"] for r in RULES] == [f"R{i:03d}" for i in range(1, 101)]


def test_rule_group_counts_match_specification():
    counts = {}
    for rule in RULES:
        counts[rule["rule_group"]] = counts.get(rule["rule_group"], 0) + 1
    assert counts == EXPECTED_GROUP_COUNTS
    assert sum(counts.values()) == 100


def test_engine_contains_100_rules_plus_fallback():
    assert len(ENGINE.get_rules()) == 101


def test_assertion_catalog_has_300_unique_assertions_30_per_subsystem():
    assert len(ASSERTION_ROWS) == 300
    assert len({row["const_name"] for row in ASSERTION_ROWS}) == 300
    assert len(ALL_ASSERTIONS) == 300 and len(set(ALL_ASSERTIONS)) == 300
    assert all(len(values) == 30 for values in ASSERTIONS.values())
    assert len(ASSERTIONS) == 10


def test_every_assertion_has_a_question():
    assert set(QUESTIONS) == set(ALL_ASSERTIONS)
    assert all(text.endswith("?") for text in QUESTIONS.values())


def test_every_rule_condition_is_a_known_assertion_and_every_assertion_is_used():
    used = set()
    for rule in RULES:
        for condition in _conditions(rule):
            assert condition in ALL_ASSERTIONS, (rule["rule_id"], condition)
            used.add(condition)
    assert used == set(ALL_ASSERTIONS)


def test_every_diagnosis_has_name_severity_and_advice():
    for rule in RULES:
        info = DIAGNOSES[rule["then_diagnosis"]]
        assert info["name"] and info["advice"]
        assert info["severity"] in ("low", "medium", "high", "critical")
    assert "NO_DIAGNOSIS" in DIAGNOSES


# ----------------------------------------------------------------- every rule
@pytest.mark.parametrize("rule", RULES, ids=[r["rule_id"] for r in RULES])
def test_rule_fires_when_all_conditions_are_true(rule):
    ENGINE.run_diagnosis(_conditions(rule))
    fired = {f.rule_id: f for f in ENGINE.fired_rules}
    assert rule["rule_id"] in fired
    assert fired[rule["rule_id"]].diagnosis_code == rule["then_diagnosis"]
    assert fired[rule["rule_id"]].salience == int(rule["salience"])


@pytest.mark.parametrize("rule", RULES, ids=[r["rule_id"] for r in RULES])
def test_rule_does_not_fire_when_a_condition_is_missing(rule):
    conditions = _conditions(rule)
    for missing in conditions:
        ENGINE.run_diagnosis([c for c in conditions if c != missing])
        assert rule["rule_id"] not in ENGINE.fired_rule_ids(), (rule["rule_id"], missing)


# ----------------------------------------------------------------- one test per rule group
@pytest.mark.parametrize("group", [name for name, _ in RULE_GROUPS])
def test_all_rules_of_group_fire(group):
    group_rules = [r for r in RULES if r["rule_group"] == group]
    assert len(group_rules) == EXPECTED_GROUP_COUNTS[group]
    for rule in group_rules:
        ENGINE.run_diagnosis(_conditions(rule))
        assert rule["rule_id"] in ENGINE.fired_rule_ids()
