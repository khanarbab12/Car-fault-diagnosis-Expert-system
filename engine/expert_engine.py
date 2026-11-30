"""Forward-chaining car fault diagnosis engine."""

from typing import Iterable, List

from engine.conflict_resolution import (
    FiredRule,
    RankedDiagnosis,
    compute_confidence,
    rank_diagnoses,
)
from engine.fact_definitions import Diagnosis, Observation, Symptom
from engine.rule_engine import KnowledgeEngine
from knowledge_base.facts import ASSERTION_KIND, OBSERVATION, is_valid_assertion
from knowledge_base.rules import (
    BatteryRules,
    BrakeRules,
    CoolingRules,
    ElectricalRules,
    EngineRules,
    ExhaustRules,
    FallbackRules,
    FuelSystemRules,
    IgnitionRules,
    SuspensionRules,
    TransmissionRules,
)


class CarFaultExpertEngine(
    EngineRules,
    BatteryRules,
    FuelSystemRules,
    IgnitionRules,
    CoolingRules,
    BrakeRules,
    TransmissionRules,
    ElectricalRules,
    ExhaustRules,
    SuspensionRules,
    FallbackRules,
    KnowledgeEngine,
):
    """Rule-based diagnosis engine (100 specific rules + one fallback)."""

    def __init__(self) -> None:
        super().__init__()
        self.fired_rules: List[FiredRule] = []
        self.asserted: List[str] = []

    def reset(self) -> None:
        """Clear working memory and the per-run diagnostics state."""
        super().reset()
        if hasattr(self, "fired_rules"):
            self.fired_rules = []
        if hasattr(self, "asserted"):
            self.asserted = []

    @staticmethod
    def _normalize_names(names: Iterable[str]) -> List[str]:
        """Validate and normalize assertion names before changing engine state."""
        if names is None or isinstance(names, (str, bytes)):
            raise TypeError("names must be an iterable of assertion-name strings, not a single string")
        try:
            iterator = iter(names)
        except TypeError as exc:
            raise TypeError("names must be an iterable of assertion-name strings") from exc

        normalized: List[str] = []
        unknown: List[str] = []
        for raw in iterator:
            if not isinstance(raw, str):
                raise TypeError(f"assertion names must be strings, got {type(raw).__name__}")
            name = raw.strip().lower()
            if not name:
                continue
            if not is_valid_assertion(name):
                unknown.append(name)
            elif name not in normalized:
                normalized.append(name)
        if unknown:
            raise ValueError("Unknown assertion name(s): " + ", ".join(dict.fromkeys(unknown)))
        return normalized

    def conclude(self, rule_id: str, diagnosis_code: str, salience: int, conditions) -> None:
        """Record a fired rule and assert its Diagnosis fact."""
        conditions = tuple(conditions)
        score = compute_confidence(len(conditions), salience)
        self.fired_rules.append(
            FiredRule(rule_id, diagnosis_code, salience, conditions, score)
        )
        self.declare(
            Diagnosis(
                code=diagnosis_code,
                rule_id=rule_id,
                confidence=score,
                salience=salience,
            )
        )

    def assert_symptoms(self, names: Iterable[str]) -> None:
        """Add validated assertions (duplicates are ignored)."""
        normalized = self._normalize_names(names)
        pending = [name for name in normalized if name not in self.asserted]
        facts = []
        for name in pending:
            fact_class = Observation if ASSERTION_KIND[name] == OBSERVATION else Symptom
            facts.append(fact_class(name=name))
        self.declare(*facts)
        self.asserted.extend(pending)

    def run_diagnosis(self, names: Iterable[str]) -> List[RankedDiagnosis]:
        """Reset, validate, assert facts, infer and return ranked diagnoses.

        All input is validated before working memory is reset or mutated. This
        prevents partial fact declarations when one item in a batch is invalid.
        """
        normalized = self._normalize_names(names)
        self.reset()
        self.fired_rules = []
        self.asserted = []
        self.assert_symptoms(normalized)
        self.run()
        ranked = rank_diagnoses(self.fired_rules)
        if not ranked:  # defensive guard; RFB should always provide a fallback
            raise RuntimeError("Inference completed without a diagnosis or fallback rule")
        return ranked

    def fired_rule_ids(self) -> List[str]:
        """Ids of all rules that fired in the last run."""
        return [fired.rule_id for fired in self.fired_rules]
