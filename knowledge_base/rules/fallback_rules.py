"""Fallback rule (RFB): reports "No diagnosis found" when no specific rule matched."""

from engine.fact_definitions import Diagnosis
from engine.rule_engine import NOT, Rule
from knowledge_base.diagnoses import NO_DIAGNOSIS


class FallbackRules:
    """Safety net so the system never ends without an answer."""

    # Salience -1000 makes this the very last rule to be considered. It only stays on the
    # agenda while no Diagnosis fact exists.
    @Rule(NOT(Diagnosis()), salience=-1000)
    def rfb_no_diagnosis_found(self):
        """RFB: no specific rule fired."""
        self.conclude("RFB", NO_DIAGNOSIS, -1000, ())
