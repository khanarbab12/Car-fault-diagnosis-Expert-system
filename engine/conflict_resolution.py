"""Deterministic conflict resolution for overlapping diagnosis rules.

The numeric ``confidence`` field is retained for API compatibility, but it is a
heuristic rule-match score. It is NOT a calibrated probability that a vehicle
has the stated fault.
"""

from dataclasses import dataclass, field
import math
from numbers import Real
from typing import Dict, Iterable, List, Tuple

from knowledge_base.diagnoses import DIAGNOSES, get_diagnosis

SEVERITY_WEIGHT = {"low": 1, "medium": 2, "high": 3, "critical": 4}


@dataclass
class FiredRule:
    """Record of one rule firing, kept for ranking and explanation."""

    rule_id: str
    diagnosis_code: str
    salience: int
    conditions: Tuple[str, ...]
    confidence: float


@dataclass
class RankedDiagnosis:
    """A diagnosis after conflict resolution."""

    code: str
    name: str
    severity: str
    advice: str
    confidence: float
    max_salience: int
    rule_ids: List[str] = field(default_factory=list)
    rank: int = 0

    @property
    def match_score(self) -> float:
        """Alias clarifying that ``confidence`` is a heuristic score."""
        return self.confidence


def compute_confidence(n_conditions: int, salience: int) -> float:
    """Compute a heuristic rule-match score (not a statistical probability)."""
    if isinstance(n_conditions, bool) or not isinstance(n_conditions, int) or n_conditions < 0:
        raise ValueError("n_conditions must be a non-negative integer")
    if isinstance(salience, bool) or not isinstance(salience, int):
        raise ValueError("salience must be an integer")
    value = 0.45 + 0.10 * n_conditions + 0.001 * salience
    return round(max(0.0, min(0.98, value)), 3)


def combine_confidences(values: Iterable[Real]) -> float:
    """Combine heuristic scores using the certainty-factor combination formula.

    Scores must be finite numbers in [0, 1]. The result remains a heuristic
    support score; combining independent rules does not make it a probability.
    """
    remaining = 1.0
    count = 0
    try:
        iterator = iter(values)
    except TypeError as exc:
        raise TypeError("values must be an iterable of numeric scores") from exc
    for value in iterator:
        if isinstance(value, bool) or not isinstance(value, Real):
            raise TypeError("each score must be a real number")
        if not math.isfinite(float(value)) or not 0.0 <= float(value) <= 1.0:
            raise ValueError("each score must be finite and between 0 and 1")
        remaining *= 1.0 - float(value)
        count += 1
    if count == 0:
        return 0.0
    return round(1.0 - remaining, 3)


def rank_diagnoses(fired_rules: List[FiredRule]) -> List[RankedDiagnosis]:
    """Group fired rules by diagnosis and sort them best-first."""
    if fired_rules is None:
        raise TypeError("fired_rules cannot be None")
    grouped: Dict[str, List[FiredRule]] = {}
    for fired in fired_rules:
        if not isinstance(fired, FiredRule):
            raise TypeError("fired_rules must contain FiredRule instances")
        if fired.diagnosis_code not in DIAGNOSES:
            raise ValueError(f"Unknown diagnosis code: {fired.diagnosis_code!r}")
        info = get_diagnosis(fired.diagnosis_code)
        if info is None or info.get("severity") not in SEVERITY_WEIGHT:
            raise ValueError(f"Invalid diagnosis metadata for {fired.diagnosis_code!r}")
        grouped.setdefault(fired.diagnosis_code, []).append(fired)

    ranked = []
    for code, items in grouped.items():
        info = get_diagnosis(code)
        ranked.append(
            RankedDiagnosis(
                code=code,
                name=info["name"],
                severity=info["severity"],
                advice=info["advice"],
                confidence=combine_confidences(f.confidence for f in items),
                max_salience=max(f.salience for f in items),
                rule_ids=sorted(f.rule_id for f in items),
            )
        )

    ranked.sort(
        key=lambda d: (-d.confidence, -d.max_salience, -SEVERITY_WEIGHT[d.severity], d.code)
    )
    for position, diagnosis in enumerate(ranked, start=1):
        diagnosis.rank = position
    return ranked
