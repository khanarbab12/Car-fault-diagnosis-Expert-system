"""Typed fact records used by the dependency-free inference engine."""

from engine.rule_engine import Fact


class Symptom(Fact):
    """A driver-reported symptom. Field: ``name`` (an assertion constant)."""


class Observation(Fact):
    """An inspection or test finding. Field: ``name`` (an assertion constant)."""


class Diagnosis(Fact):
    """A conclusion asserted by a rule."""
