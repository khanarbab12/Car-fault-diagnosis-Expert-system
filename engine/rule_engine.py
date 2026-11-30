"""A small forward-chaining rule engine for this project's fact patterns.

Only the constructs used by this knowledge base are implemented: facts with
field equality constraints, conjunctive rule patterns, salience ordering and
negated patterns. A rule fires at most once per run. This keeps the inference
engine deterministic and removes the fragile Experta/frozendict dependency.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, Iterable, List, Tuple, Type


class Fact(dict):
    """Dictionary-like fact or pattern. Values are matched by exact equality."""

    def __init__(self, **fields: Any) -> None:
        super().__init__(fields)


@dataclass(frozen=True)
class NegatedPattern:
    pattern: Fact


@dataclass(frozen=True)
class RuleSpec:
    patterns: Tuple[Any, ...]
    salience: int = 0


@dataclass(frozen=True)
class RuleInfo:
    """Read-only rule metadata returned by ``KnowledgeEngine.get_rules``."""

    name: str
    salience: int
    patterns: Tuple[Any, ...]


class _NotFactory:
    def __call__(self, pattern: Fact) -> NegatedPattern:
        if not isinstance(pattern, Fact):
            raise TypeError("NOT() expects a Fact pattern")
        return NegatedPattern(pattern)


NOT = _NotFactory()


def Rule(*patterns: Any, salience: int = 0) -> Callable:
    """Attach match patterns and a salience to a rule method."""
    if not patterns:
        raise ValueError("A rule must contain at least one pattern")
    if isinstance(salience, bool) or not isinstance(salience, int):
        raise TypeError("Rule salience must be an integer")
    for pattern in patterns:
        candidate = pattern.pattern if isinstance(pattern, NegatedPattern) else pattern
        if not isinstance(candidate, Fact):
            raise TypeError("Rule patterns must be Fact instances or NOT(Fact)")

    spec = RuleSpec(tuple(patterns), salience)

    def decorate(method: Callable) -> Callable:
        if not callable(method):
            raise TypeError("Rule decorator can only decorate a callable")
        setattr(method, "__expert_rule__", spec)
        return method

    return decorate


class KnowledgeEngine:
    """Deterministic matcher with one activation per matching rule per run."""

    def __init__(self) -> None:
        self._facts: List[Fact] = []

    def reset(self) -> None:
        """Discard all facts before the next diagnosis."""
        self._facts = []

    def declare(self, *facts: Fact) -> None:
        """Add one or more fact instances to the working memory."""
        if not facts:
            return
        for fact in facts:
            if not isinstance(fact, Fact):
                raise TypeError(f"Expected a Fact instance, got {type(fact).__name__}")
        self._facts.extend(facts)

    def _rule_methods(self) -> List[Tuple[RuleInfo, Callable]]:
        discovered = []
        seen = set()
        # Include inherited mixin methods; class MRO order is stable.
        for cls in type(self).__mro__:
            for name, member in cls.__dict__.items():
                spec = getattr(member, "__expert_rule__", None)
                if spec is None or name in seen:
                    continue
                seen.add(name)
                discovered.append((RuleInfo(name, spec.salience, spec.patterns), getattr(self, name)))
        return discovered

    def get_rules(self) -> List[RuleInfo]:
        """Return all registered rules (including inherited rule mixins)."""
        return [info for info, _method in self._rule_methods()]

    @staticmethod
    def _matches_pattern(pattern: Fact, facts: Iterable[Fact]) -> bool:
        expected_type = type(pattern)
        for fact in facts:
            if isinstance(fact, expected_type) and all(fact.get(key) == value for key, value in pattern.items()):
                return True
        return False

    def _matches_rule(self, info: RuleInfo) -> bool:
        for pattern in info.patterns:
            if isinstance(pattern, NegatedPattern):
                if self._matches_pattern(pattern.pattern, self._facts):
                    return False
            elif not self._matches_pattern(pattern, self._facts):
                return False
        return True

    def run(self, steps: int = 1000) -> int:
        """Fire every currently matching rule once, in descending salience order.

        Negated rules are evaluated only after positive rules, so the fallback
        rule cannot run before a specific rule has had a chance to conclude.
        ``steps`` is retained as a defensive activation ceiling.
        """
        if isinstance(steps, bool) or not isinstance(steps, int) or steps < 1:
            raise ValueError("steps must be a positive integer")
        rules = self._rule_methods()
        rules.sort(key=lambda item: (any(isinstance(p, NegatedPattern) for p in item[0].patterns), -item[0].salience, item[0].name))
        fired = 0
        for info, method in rules:
            if fired >= steps:
                raise RuntimeError(f"Rule activation limit ({steps}) exceeded")
            if self._matches_rule(info):
                method()
                fired += 1
        return fired
