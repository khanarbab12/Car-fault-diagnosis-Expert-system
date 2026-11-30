"""Explanation and readable report formatting."""

from typing import Iterable, List, Optional

from engine.conflict_resolution import FiredRule, RankedDiagnosis
from engine.safety import get_safety_alerts
from knowledge_base.diagnoses import NO_DIAGNOSIS, get_diagnosis
from knowledge_base.facts import ASSERTION_KIND, ASSERTION_TEXT


def _describe(condition: str) -> str:
    kind = ASSERTION_KIND.get(condition, "fact")
    text = ASSERTION_TEXT.get(condition, condition)
    return f"[{kind}] {text}"


def explain_diagnosis(
    diagnosis: RankedDiagnosis,
    fired_rules: Iterable[FiredRule],
    others: Optional[List[RankedDiagnosis]] = None,
) -> str:
    """Explain which rules fired and which facts satisfied each rule."""
    lines = [
        f"WHY: {diagnosis.name} ({diagnosis.code})",
        f"  Rule-match score {diagnosis.confidence:.0%} (heuristic, not a statistical probability); "
        f"severity {diagnosis.severity}, highest rule salience {diagnosis.max_salience}.",
    ]
    if diagnosis.code == NO_DIAGNOSIS:
        lines.append("  No specific rule had all of its conditions satisfied, so the fallback rule RFB fired.")
        lines.append("  Add more symptoms or inspection findings and run the diagnosis again.")
        return "\n".join(lines)

    rules = [f for f in fired_rules if f.diagnosis_code == diagnosis.code]
    for fired in sorted(rules, key=lambda f: f.rule_id):
        lines.append(
            f"  Rule {fired.rule_id} fired (salience {fired.salience}, "
            f"rule-match contribution {fired.confidence:.0%}) because all {len(fired.conditions)} conditions were true:"
        )
        for condition in fired.conditions:
            lines.append(f"    - {_describe(condition)}")
    if others:
        rivals = [d for d in others if d.code != diagnosis.code and d.code != NO_DIAGNOSIS]
        if rivals:
            lines.append("  Conflict resolution: other rules also fired, but this diagnosis ranked first on")
            lines.append("  combined rule-match score (then salience, then severity):")
            for rival in rivals[:3]:
                lines.append(f"    - {rival.name}: {rival.confidence:.0%} heuristic score")
    return "\n".join(lines)


def format_result(
    ranked: List[RankedDiagnosis],
    fired_rules: Iterable[FiredRule],
    show_others: int = 3,
    assertions: Optional[Iterable[str]] = None,
) -> str:
    """Full report with safety-first warnings, rule explanation and alternatives."""
    fired_rules = list(fired_rules or [])
    if isinstance(assertions, (str, bytes)):
        raise TypeError("assertions must be an iterable of assertion names, not a string")
    if isinstance(show_others, bool) or not isinstance(show_others, int) or show_others < 0:
        raise ValueError("show_others must be a non-negative integer")

    lines = ["=" * 64]
    asserted = list(assertions) if assertions is not None else []
    alerts = get_safety_alerts(asserted)
    if alerts:
        lines.append("SAFETY FIRST — read before driving:")
        for alert in alerts:
            lines.append(f"  [{alert.code}] {alert.title}")
            lines.append(f"  {alert.instruction}")
        lines.append("-" * 64)

    if not ranked:
        lines.extend([
            "NO DIAGNOSIS RESULT AVAILABLE",
            "The inference engine returned no ranked result. Please run the diagnosis again or have the vehicle inspected.",
            "=" * 64,
        ])
        return "\n".join(lines)

    top = ranked[0]
    lines.extend([
        f"MOST LIKELY FAULT: {top.name}",
        f"Code: {top.code}   Rule-match score: {top.confidence:.0%} (heuristic)   Severity: {top.severity.upper()}",
        "Note: the score ranks matching rules; it is not a measured probability or a substitute for inspection.",
        "-" * 64,
        "Advice:",
        f"  {top.advice}",
        "-" * 64,
        explain_diagnosis(top, fired_rules, ranked),
    ])
    if assertions is not None and not asserted:
        lines.append("No symptoms or inspection findings were selected; this is a fallback result only.")

    others = [d for d in ranked[1:] if d.code != NO_DIAGNOSIS][:show_others]
    if others:
        lines.append("-" * 64)
        lines.append("Other possible faults:")
        for diagnosis in others:
            lines.append(f"  {diagnosis.rank}. {diagnosis.name} ({diagnosis.confidence:.0%} heuristic score, {diagnosis.severity})")
            lines.append(f"     Advice: {diagnosis.advice}")
    lines.append("=" * 64)
    return "\n".join(lines)
