"""Brake System rules (10 rules): R056 to R065.

Pads, rotors, hydraulics, booster, calipers, ABS and the parking brake.

Each rule asserts a ``Diagnosis`` by calling ``self.conclude(...)``, which also records
the rule id, diagnosis code, salience and conditions for the explanation facility.
"""

# Rule declarations use the project-local, dependency-free matcher.
from engine.fact_definitions import Observation, Symptom
from engine.rule_engine import Rule
from knowledge_base.facts import (
    BRK_ABS_LIGHT,
    BRK_ABS_PUMP_CODE,
    BRK_AIR_IN_LINES,
    BRK_BOOSTER_NO_ASSIST,
    BRK_CABLE_SEIZED,
    BRK_CALIPER_STICKING,
    BRK_DRAG,
    BRK_DRUM_WORN,
    BRK_FLUID_LOW,
    BRK_FLUID_OLD,
    BRK_GRIND,
    BRK_HARD_PEDAL,
    BRK_HOSE_SWOLLEN,
    BRK_LONG_STOP,
    BRK_MASTER_LEAK,
    BRK_ONE_WHEEL_HOT,
    BRK_PADS_THIN,
    BRK_PADS_UNEVEN,
    BRK_PARKING_WEAK,
    BRK_PEDAL_PULSE,
    BRK_PEDAL_SINKS,
    BRK_PULL_SIDE,
    BRK_ROTORS_SCORED,
    BRK_ROTORS_WARPED,
    BRK_SPONGY_PEDAL,
    BRK_SQUEAL,
    BRK_WARNING_LIGHT,
    BRK_WHEEL_LEAK,
    BRK_WHEEL_SENSOR_CODE,
    BRK_WHEEL_SHAKE,
)


class BrakeRules:
    """Brake System knowledge (10 rules)."""

    @Rule(
        Symptom(name=BRK_SQUEAL),
        Observation(name=BRK_PADS_THIN),
        Symptom(name=BRK_LONG_STOP),
        Symptom(name=BRK_WARNING_LIGHT),
        salience=70,
    )
    def r056_brk_pads_worn(self):
        """R056: Worn brake pads (high)."""
        self.conclude(
            "R056",
            "BRK_PADS_WORN",
            70,
            (BRK_SQUEAL, BRK_PADS_THIN, BRK_LONG_STOP, BRK_WARNING_LIGHT,),
        )

    @Rule(
        Symptom(name=BRK_GRIND),
        Observation(name=BRK_PADS_THIN),
        Observation(name=BRK_ROTORS_SCORED),
        salience=95,
    )
    def r057_brk_metal_on_metal(self):
        """R057: Pads worn to the backing plate (critical)."""
        self.conclude(
            "R057",
            "BRK_METAL_ON_METAL",
            95,
            (BRK_GRIND, BRK_PADS_THIN, BRK_ROTORS_SCORED,),
        )

    @Rule(
        Symptom(name=BRK_WHEEL_SHAKE),
        Symptom(name=BRK_PEDAL_PULSE),
        Observation(name=BRK_ROTORS_WARPED),
        salience=60,
    )
    def r058_brk_rotors_warped(self):
        """R058: Warped brake rotors (medium)."""
        self.conclude(
            "R058",
            "BRK_ROTORS_WARPED",
            60,
            (BRK_WHEEL_SHAKE, BRK_PEDAL_PULSE, BRK_ROTORS_WARPED,),
        )

    @Rule(
        Symptom(name=BRK_SPONGY_PEDAL),
        Observation(name=BRK_AIR_IN_LINES),
        Observation(name=BRK_FLUID_OLD),
        salience=75,
    )
    def r059_brk_air_in_system(self):
        """R059: Air in the brake hydraulic system (high)."""
        self.conclude(
            "R059",
            "BRK_AIR_IN_SYSTEM",
            75,
            (BRK_SPONGY_PEDAL, BRK_AIR_IN_LINES, BRK_FLUID_OLD,),
        )

    @Rule(
        Symptom(name=BRK_PEDAL_SINKS),
        Observation(name=BRK_MASTER_LEAK),
        Observation(name=BRK_FLUID_LOW),
        salience=95,
    )
    def r060_brk_master_cylinder_failure(self):
        """R060: Failing master cylinder (critical)."""
        self.conclude(
            "R060",
            "BRK_MASTER_CYLINDER_FAILURE",
            95,
            (BRK_PEDAL_SINKS, BRK_MASTER_LEAK, BRK_FLUID_LOW,),
        )

    @Rule(
        Symptom(name=BRK_HARD_PEDAL),
        Observation(name=BRK_BOOSTER_NO_ASSIST),
        Symptom(name=BRK_LONG_STOP),
        salience=85,
    )
    def r061_brk_booster_failure(self):
        """R061: Brake booster failure (high)."""
        self.conclude(
            "R061",
            "BRK_BOOSTER_FAILURE",
            85,
            (BRK_HARD_PEDAL, BRK_BOOSTER_NO_ASSIST, BRK_LONG_STOP,),
        )

    @Rule(
        Symptom(name=BRK_PULL_SIDE),
        Observation(name=BRK_CALIPER_STICKING),
        Observation(name=BRK_ONE_WHEEL_HOT),
        Observation(name=BRK_PADS_UNEVEN),
        salience=80,
    )
    def r062_brk_caliper_seized(self):
        """R062: Seized brake caliper (high)."""
        self.conclude(
            "R062",
            "BRK_CALIPER_SEIZED",
            80,
            (BRK_PULL_SIDE, BRK_CALIPER_STICKING, BRK_ONE_WHEEL_HOT, BRK_PADS_UNEVEN,),
        )

    @Rule(
        Observation(name=BRK_HOSE_SWOLLEN),
        Observation(name=BRK_WHEEL_LEAK),
        Symptom(name=BRK_DRAG),
        salience=70,
    )
    def r063_brk_hose_deterioration(self):
        """R063: Deteriorated brake hose or wheel leak (high)."""
        self.conclude(
            "R063",
            "BRK_HOSE_DETERIORATION",
            70,
            (BRK_HOSE_SWOLLEN, BRK_WHEEL_LEAK, BRK_DRAG,),
        )

    @Rule(
        Symptom(name=BRK_ABS_LIGHT),
        Observation(name=BRK_WHEEL_SENSOR_CODE),
        Observation(name=BRK_ABS_PUMP_CODE),
        salience=45,
    )
    def r064_brk_abs_sensor_fault(self):
        """R064: ABS wheel sensor or pump fault (medium)."""
        self.conclude(
            "R064",
            "BRK_ABS_SENSOR_FAULT",
            45,
            (BRK_ABS_LIGHT, BRK_WHEEL_SENSOR_CODE, BRK_ABS_PUMP_CODE,),
        )

    @Rule(
        Symptom(name=BRK_PARKING_WEAK),
        Observation(name=BRK_CABLE_SEIZED),
        Observation(name=BRK_DRUM_WORN),
        salience=50,
    )
    def r065_brk_parking_brake_fault(self):
        """R065: Parking brake fault (medium)."""
        self.conclude(
            "R065",
            "BRK_PARKING_BRAKE_FAULT",
            50,
            (BRK_PARKING_WEAK, BRK_CABLE_SEIZED, BRK_DRUM_WORN,),
        )
