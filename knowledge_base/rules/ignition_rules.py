"""Ignition System rules (10 rules): R036 to R045.

Spark plugs, coils, wires, distributor parts, crank and cam sensors, timing and detonation.

Each rule asserts a ``Diagnosis`` by calling ``self.conclude(...)``, which also records
the rule id, diagnosis code, salience and conditions for the explanation facility.
"""

# Rule declarations use the project-local, dependency-free matcher.
from engine.fact_definitions import Observation, Symptom
from engine.rule_engine import Rule
from knowledge_base.facts import (
    IGN_BACKFIRE,
    IGN_CAM_CODE,
    IGN_CAP_CRACKED,
    IGN_COIL_CODE,
    IGN_COIL_RESISTANCE,
    IGN_CRANK_CODE,
    IGN_FLASHING_LIGHT,
    IGN_FUEL_USE,
    IGN_HARD_START,
    IGN_KNOCK_CODE,
    IGN_MISFIRE_ACCEL,
    IGN_MISFIRE_CODE_SINGLE,
    IGN_MISFIRE_WET,
    IGN_MODULE_HOT,
    IGN_NO_SPARK_ALL,
    IGN_NO_SPARK_ONE,
    IGN_NO_START_NO_SPARK,
    IGN_PINGING,
    IGN_PLUGS_FOULED,
    IGN_PLUGS_MELTED,
    IGN_PLUGS_OVERDUE,
    IGN_PLUGS_WORN,
    IGN_POOR_ACCEL,
    IGN_ROUGH_IDLE,
    IGN_SHAKES_IDLE,
    IGN_SPARK_WEAK,
    IGN_STALLS_HOT,
    IGN_TACH_JUMPS,
    IGN_TIMING_OFF,
    IGN_WIRES_CRACKED,
)


class IgnitionRules:
    """Ignition System knowledge (10 rules)."""

    @Rule(
        Symptom(name=IGN_MISFIRE_ACCEL),
        Observation(name=IGN_PLUGS_WORN),
        Observation(name=IGN_PLUGS_OVERDUE),
        Symptom(name=IGN_POOR_ACCEL),
        salience=70,
    )
    def r036_ign_worn_plugs(self):
        """R036: Worn spark plugs (low)."""
        self.conclude(
            "R036",
            "IGN_WORN_PLUGS",
            70,
            (IGN_MISFIRE_ACCEL, IGN_PLUGS_WORN, IGN_PLUGS_OVERDUE, IGN_POOR_ACCEL,),
        )

    @Rule(
        Symptom(name=IGN_FLASHING_LIGHT),
        Observation(name=IGN_NO_SPARK_ONE),
        Observation(name=IGN_COIL_RESISTANCE),
        Observation(name=IGN_COIL_CODE),
        salience=85,
    )
    def r037_ign_coil_failure(self):
        """R037: Failed ignition coil (high)."""
        self.conclude(
            "R037",
            "IGN_COIL_FAILURE",
            85,
            (IGN_FLASHING_LIGHT, IGN_NO_SPARK_ONE, IGN_COIL_RESISTANCE, IGN_COIL_CODE,),
        )

    @Rule(
        Symptom(name=IGN_MISFIRE_WET),
        Observation(name=IGN_WIRES_CRACKED),
        Observation(name=IGN_SPARK_WEAK),
        Symptom(name=IGN_ROUGH_IDLE),
        salience=60,
    )
    def r038_ign_plug_wire_fault(self):
        """R038: Defective spark plug wires (medium)."""
        self.conclude(
            "R038",
            "IGN_PLUG_WIRE_FAULT",
            60,
            (IGN_MISFIRE_WET, IGN_WIRES_CRACKED, IGN_SPARK_WEAK, IGN_ROUGH_IDLE,),
        )

    @Rule(
        Observation(name=IGN_CAP_CRACKED),
        Symptom(name=IGN_MISFIRE_WET),
        Symptom(name=IGN_HARD_START),
        salience=60,
    )
    def r039_ign_distributor_cap_fault(self):
        """R039: Cracked distributor cap (medium)."""
        self.conclude(
            "R039",
            "IGN_DISTRIBUTOR_CAP_FAULT",
            60,
            (IGN_CAP_CRACKED, IGN_MISFIRE_WET, IGN_HARD_START,),
        )

    @Rule(
        Symptom(name=IGN_NO_START_NO_SPARK),
        Observation(name=IGN_NO_SPARK_ALL),
        Observation(name=IGN_CRANK_CODE),
        Symptom(name=IGN_TACH_JUMPS),
        salience=92,
    )
    def r040_ign_crank_sensor_failure(self):
        """R040: Failed crankshaft position sensor (high)."""
        self.conclude(
            "R040",
            "IGN_CRANK_SENSOR_FAILURE",
            92,
            (IGN_NO_START_NO_SPARK, IGN_NO_SPARK_ALL, IGN_CRANK_CODE, IGN_TACH_JUMPS,),
        )

    @Rule(
        Observation(name=IGN_CAM_CODE),
        Symptom(name=IGN_HARD_START),
        Symptom(name=IGN_ROUGH_IDLE),
        salience=65,
    )
    def r041_ign_cam_sensor_fault(self):
        """R041: Camshaft position sensor fault (medium)."""
        self.conclude(
            "R041",
            "IGN_CAM_SENSOR_FAULT",
            65,
            (IGN_CAM_CODE, IGN_HARD_START, IGN_ROUGH_IDLE,),
        )

    @Rule(
        Observation(name=IGN_TIMING_OFF),
        Symptom(name=IGN_BACKFIRE),
        Symptom(name=IGN_FUEL_USE),
        salience=75,
    )
    def r042_ign_timing_incorrect(self):
        """R042: Ignition timing out of specification (medium)."""
        self.conclude(
            "R042",
            "IGN_TIMING_INCORRECT",
            75,
            (IGN_TIMING_OFF, IGN_BACKFIRE, IGN_FUEL_USE,),
        )

    @Rule(
        Observation(name=IGN_MODULE_HOT),
        Symptom(name=IGN_STALLS_HOT),
        Observation(name=IGN_NO_SPARK_ALL),
        salience=80,
    )
    def r043_ign_module_heat_failure(self):
        """R043: Ignition module failing when hot (high)."""
        self.conclude(
            "R043",
            "IGN_MODULE_HEAT_FAILURE",
            80,
            (IGN_MODULE_HOT, IGN_STALLS_HOT, IGN_NO_SPARK_ALL,),
        )

    @Rule(
        Observation(name=IGN_PLUGS_MELTED),
        Symptom(name=IGN_PINGING),
        Observation(name=IGN_KNOCK_CODE),
        salience=88,
    )
    def r044_ign_pre_ignition(self):
        """R044: Pre-ignition or detonation damage (critical)."""
        self.conclude(
            "R044",
            "IGN_PRE_IGNITION",
            88,
            (IGN_PLUGS_MELTED, IGN_PINGING, IGN_KNOCK_CODE,),
        )

    @Rule(
        Observation(name=IGN_PLUGS_FOULED),
        Symptom(name=IGN_SHAKES_IDLE),
        Symptom(name=IGN_FUEL_USE),
        Observation(name=IGN_MISFIRE_CODE_SINGLE),
        salience=50,
    )
    def r045_ign_fouled_plugs_carbon(self):
        """R045: Carbon-fouled spark plugs (low)."""
        self.conclude(
            "R045",
            "IGN_FOULED_PLUGS_CARBON",
            50,
            (IGN_PLUGS_FOULED, IGN_SHAKES_IDLE, IGN_FUEL_USE, IGN_MISFIRE_CODE_SINGLE,),
        )
