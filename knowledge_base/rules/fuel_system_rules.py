"""Fuel System rules (10 rules): R026 to R035.

Fuel delivery, pressure, injectors, contamination, lines and EVAP leaks.

Each rule asserts a ``Diagnosis`` by calling ``self.conclude(...)``, which also records
the rule id, diagnosis code, salience and conditions for the explanation facility.
"""

# Rule declarations use the project-local, dependency-free matcher.
from engine.fact_definitions import Observation, Symptom
from engine.rule_engine import Rule
from knowledge_base.facts import (
    FUE_CAP_LOOSE,
    FUE_DIES_CORNERING,
    FUE_EVAP_CODE,
    FUE_FILTER_OLD,
    FUE_FLOW_LOW,
    FUE_FUEL_IN_VACUUM,
    FUE_HARD_START,
    FUE_HESITATION_ACCEL,
    FUE_HOT_RESTART,
    FUE_INJECTOR_LEAK,
    FUE_INJECTOR_SPRAY_POOR,
    FUE_LEAN_CODE,
    FUE_LINE_LEAK,
    FUE_LONG_CRANK,
    FUE_NO_INJECTOR_PULSE,
    FUE_NO_PUMP_PRIME,
    FUE_POOR_MPG,
    FUE_POWER_LOSS_HILL,
    FUE_PRESSURE_DROPS,
    FUE_PRESSURE_LOW,
    FUE_RICH_CODE,
    FUE_SMELL_CABIN,
    FUE_SMELL_OUTSIDE,
    FUE_SPUTTER_HIGHWAY,
    FUE_STALLS_ACCEL,
    FUE_SURGING_CRUISE,
    FUE_TANK_DEBRIS,
    FUE_TANK_WHINE,
    FUE_TRIM_HIGH,
    FUE_WATER_IN_FUEL,
)


class FuelSystemRules:
    """Fuel System knowledge (10 rules)."""

    @Rule(
        Symptom(name=FUE_LONG_CRANK),
        Observation(name=FUE_NO_PUMP_PRIME),
        Observation(name=FUE_NO_INJECTOR_PULSE),
        salience=90,
    )
    def r026_fue_fuel_delivery_failure(self):
        """R026: No fuel delivery (pump relay or pump circuit) (high)."""
        self.conclude(
            "R026",
            "FUE_FUEL_DELIVERY_FAILURE",
            90,
            (FUE_LONG_CRANK, FUE_NO_PUMP_PRIME, FUE_NO_INJECTOR_PULSE,),
        )

    @Rule(
        Symptom(name=FUE_TANK_WHINE),
        Symptom(name=FUE_POWER_LOSS_HILL),
        Observation(name=FUE_PRESSURE_LOW),
        Symptom(name=FUE_DIES_CORNERING),
        salience=75,
    )
    def r027_fue_pump_weak(self):
        """R027: Weak fuel pump (high)."""
        self.conclude(
            "R027",
            "FUE_PUMP_WEAK",
            75,
            (FUE_TANK_WHINE, FUE_POWER_LOSS_HILL, FUE_PRESSURE_LOW, FUE_DIES_CORNERING,),
        )

    @Rule(
        Observation(name=FUE_FILTER_OLD),
        Observation(name=FUE_FLOW_LOW),
        Symptom(name=FUE_HESITATION_ACCEL),
        salience=70,
    )
    def r028_fue_filter_clogged(self):
        """R028: Clogged fuel filter (medium)."""
        self.conclude(
            "R028",
            "FUE_FILTER_CLOGGED",
            70,
            (FUE_FILTER_OLD, FUE_FLOW_LOW, FUE_HESITATION_ACCEL,),
        )

    @Rule(
        Symptom(name=FUE_HARD_START),
        Observation(name=FUE_PRESSURE_DROPS),
        Symptom(name=FUE_HOT_RESTART),
        salience=65,
    )
    def r029_fue_pressure_leakdown(self):
        """R029: Fuel pressure leak-down (check valve or regulator) (medium)."""
        self.conclude(
            "R029",
            "FUE_PRESSURE_LEAKDOWN",
            65,
            (FUE_HARD_START, FUE_PRESSURE_DROPS, FUE_HOT_RESTART,),
        )

    @Rule(
        Observation(name=FUE_INJECTOR_LEAK),
        Symptom(name=FUE_SMELL_OUTSIDE),
        Symptom(name=FUE_POOR_MPG),
        salience=80,
    )
    def r030_fue_injector_leak(self):
        """R030: Leaking injector or fuel rail seal (critical)."""
        self.conclude(
            "R030",
            "FUE_INJECTOR_LEAK",
            80,
            (FUE_INJECTOR_LEAK, FUE_SMELL_OUTSIDE, FUE_POOR_MPG,),
        )

    @Rule(
        Observation(name=FUE_INJECTOR_SPRAY_POOR),
        Observation(name=FUE_LEAN_CODE),
        Observation(name=FUE_TRIM_HIGH),
        Symptom(name=FUE_STALLS_ACCEL),
        salience=60,
    )
    def r031_fue_injector_clogged(self):
        """R031: Clogged fuel injectors (medium)."""
        self.conclude(
            "R031",
            "FUE_INJECTOR_CLOGGED",
            60,
            (FUE_INJECTOR_SPRAY_POOR, FUE_LEAN_CODE, FUE_TRIM_HIGH, FUE_STALLS_ACCEL,),
        )

    @Rule(
        Observation(name=FUE_LINE_LEAK),
        Symptom(name=FUE_SMELL_CABIN),
        Symptom(name=FUE_SMELL_OUTSIDE),
        salience=95,
    )
    def r032_fue_line_leak(self):
        """R032: Leaking fuel line or fitting (critical)."""
        self.conclude(
            "R032",
            "FUE_LINE_LEAK",
            95,
            (FUE_LINE_LEAK, FUE_SMELL_CABIN, FUE_SMELL_OUTSIDE,),
        )

    @Rule(
        Observation(name=FUE_WATER_IN_FUEL),
        Observation(name=FUE_TANK_DEBRIS),
        Symptom(name=FUE_SPUTTER_HIGHWAY),
        salience=75,
    )
    def r033_fue_water_contamination(self):
        """R033: Water or debris in the fuel (high)."""
        self.conclude(
            "R033",
            "FUE_WATER_CONTAMINATION",
            75,
            (FUE_WATER_IN_FUEL, FUE_TANK_DEBRIS, FUE_SPUTTER_HIGHWAY,),
        )

    @Rule(
        Observation(name=FUE_EVAP_CODE),
        Observation(name=FUE_CAP_LOOSE),
        Symptom(name=FUE_SMELL_OUTSIDE),
        salience=30,
    )
    def r034_fue_evap_leak(self):
        """R034: EVAP system leak (low)."""
        self.conclude(
            "R034",
            "FUE_EVAP_LEAK",
            30,
            (FUE_EVAP_CODE, FUE_CAP_LOOSE, FUE_SMELL_OUTSIDE,),
        )

    @Rule(
        Observation(name=FUE_RICH_CODE),
        Observation(name=FUE_FUEL_IN_VACUUM),
        Symptom(name=FUE_SURGING_CRUISE),
        Symptom(name=FUE_POOR_MPG),
        salience=60,
    )
    def r035_fue_regulator_fault(self):
        """R035: Faulty fuel pressure regulator (medium)."""
        self.conclude(
            "R035",
            "FUE_REGULATOR_FAULT",
            60,
            (FUE_RICH_CODE, FUE_FUEL_IN_VACUUM, FUE_SURGING_CRUISE, FUE_POOR_MPG,),
        )
