"""All rule groups. 100 specific rules plus one fallback rule."""

from knowledge_base.rules.engine_rules import EngineRules
from knowledge_base.rules.battery_rules import BatteryRules
from knowledge_base.rules.fuel_system_rules import FuelSystemRules
from knowledge_base.rules.ignition_rules import IgnitionRules
from knowledge_base.rules.cooling_rules import CoolingRules
from knowledge_base.rules.brake_rules import BrakeRules
from knowledge_base.rules.transmission_rules import TransmissionRules
from knowledge_base.rules.electrical_rules import ElectricalRules
from knowledge_base.rules.exhaust_rules import ExhaustRules
from knowledge_base.rules.suspension_rules import SuspensionRules
from knowledge_base.rules.fallback_rules import FallbackRules

RULE_GROUPS = (
    ("engine", EngineRules),
    ("battery", BatteryRules),
    ("fuel_system", FuelSystemRules),
    ("ignition", IgnitionRules),
    ("cooling", CoolingRules),
    ("brake", BrakeRules),
    ("transmission", TransmissionRules),
    ("electrical", ElectricalRules),
    ("exhaust", ExhaustRules),
    ("suspension", SuspensionRules),
)

ALL_RULE_MIXINS = tuple(cls for _, cls in RULE_GROUPS) + (FallbackRules,)
SPECIFIC_RULE_COUNT = 100
