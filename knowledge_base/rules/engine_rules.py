"""Engine rules (15 rules): R001 to R015.

Mechanical engine faults: gasket, bearing, ring, valve and timing problems plus oil-related conditions.

Each rule asserts a ``Diagnosis`` by calling ``self.conclude(...)``, which also records
the rule id, diagnosis code, salience and conditions for the explanation facility.
"""

# Rule declarations use the project-local, dependency-free matcher.
from engine.fact_definitions import Observation, Symptom
from engine.rule_engine import Rule
from knowledge_base.facts import (
    ENG_ADJACENT_CYL_LOW,
    ENG_BLACK_SMOKE,
    ENG_BLUE_SMOKE,
    ENG_BLUE_SMOKE_STARTUP,
    ENG_CAM_CODE,
    ENG_CHECK_LIGHT,
    ENG_COMPRESSION_LOW_ALL,
    ENG_COMPRESSION_LOW_ONE,
    ENG_CRANKS_NO_START,
    ENG_HESITATION,
    ENG_HIGH_FUEL_USE,
    ENG_KNOCKING,
    ENG_LOW_POWER,
    ENG_MISFIRE,
    ENG_MISFIRE_CODE,
    ENG_OIL_CONSUMPTION,
    ENG_OIL_LEAK_VISIBLE,
    ENG_OIL_LEVEL_LOW,
    ENG_OIL_LIGHT,
    ENG_OIL_MILKY,
    ENG_OIL_OVERDUE,
    ENG_OIL_PRESSURE_LOW,
    ENG_OIL_SLUDGE,
    ENG_PLUG_OILY,
    ENG_RATTLE_COLD_START,
    ENG_ROUGH_IDLE,
    ENG_STALLS_IDLE,
    ENG_TICKING,
    ENG_VACUUM_LOW,
    ENG_WHITE_SMOKE,
)


class EngineRules:
    """Engine knowledge (15 rules)."""

    @Rule(
        Symptom(name=ENG_WHITE_SMOKE),
        Observation(name=ENG_OIL_MILKY),
        Observation(name=ENG_ADJACENT_CYL_LOW),
        salience=95,
    )
    def r001_eng_head_gasket_failure(self):
        """R001: Blown head gasket (critical)."""
        self.conclude(
            "R001",
            "ENG_HEAD_GASKET_FAILURE",
            95,
            (ENG_WHITE_SMOKE, ENG_OIL_MILKY, ENG_ADJACENT_CYL_LOW,),
        )

    @Rule(
        Symptom(name=ENG_BLUE_SMOKE),
        Symptom(name=ENG_OIL_CONSUMPTION),
        Observation(name=ENG_COMPRESSION_LOW_ALL),
        Symptom(name=ENG_LOW_POWER),
        salience=80,
    )
    def r002_eng_piston_ring_wear(self):
        """R002: Worn piston rings (high)."""
        self.conclude(
            "R002",
            "ENG_PISTON_RING_WEAR",
            80,
            (ENG_BLUE_SMOKE, ENG_OIL_CONSUMPTION, ENG_COMPRESSION_LOW_ALL, ENG_LOW_POWER,),
        )

    @Rule(
        Symptom(name=ENG_BLUE_SMOKE_STARTUP),
        Symptom(name=ENG_OIL_CONSUMPTION),
        Observation(name=ENG_PLUG_OILY),
        salience=60,
    )
    def r003_eng_valve_seal_leak(self):
        """R003: Leaking valve stem seals (medium)."""
        self.conclude(
            "R003",
            "ENG_VALVE_SEAL_LEAK",
            60,
            (ENG_BLUE_SMOKE_STARTUP, ENG_OIL_CONSUMPTION, ENG_PLUG_OILY,),
        )

    @Rule(
        Symptom(name=ENG_KNOCKING),
        Symptom(name=ENG_OIL_LIGHT),
        Observation(name=ENG_OIL_PRESSURE_LOW),
        salience=100,
    )
    def r004_eng_bearing_failure(self):
        """R004: Worn connecting rod or main bearings (critical)."""
        self.conclude(
            "R004",
            "ENG_BEARING_FAILURE",
            100,
            (ENG_KNOCKING, ENG_OIL_LIGHT, ENG_OIL_PRESSURE_LOW,),
        )

    @Rule(
        Symptom(name=ENG_OIL_LIGHT),
        Observation(name=ENG_OIL_LEVEL_LOW),
        Observation(name=ENG_OIL_LEAK_VISIBLE),
        salience=90,
    )
    def r005_eng_oil_starvation(self):
        """R005: Engine running low on oil (critical)."""
        self.conclude(
            "R005",
            "ENG_OIL_STARVATION",
            90,
            (ENG_OIL_LIGHT, ENG_OIL_LEVEL_LOW, ENG_OIL_LEAK_VISIBLE,),
        )

    @Rule(
        Symptom(name=ENG_RATTLE_COLD_START),
        Observation(name=ENG_CAM_CODE),
        Symptom(name=ENG_CHECK_LIGHT),
        Symptom(name=ENG_ROUGH_IDLE),
        salience=85,
    )
    def r006_eng_timing_chain_stretch(self):
        """R006: Stretched timing chain or worn tensioner (high)."""
        self.conclude(
            "R006",
            "ENG_TIMING_CHAIN_STRETCH",
            85,
            (ENG_RATTLE_COLD_START, ENG_CAM_CODE, ENG_CHECK_LIGHT, ENG_ROUGH_IDLE,),
        )

    @Rule(
        Symptom(name=ENG_TICKING),
        Observation(name=ENG_OIL_OVERDUE),
        Observation(name=ENG_OIL_SLUDGE),
        salience=50,
    )
    def r007_eng_lifter_noise(self):
        """R007: Noisy hydraulic lifters from dirty oil (low)."""
        self.conclude(
            "R007",
            "ENG_LIFTER_NOISE",
            50,
            (ENG_TICKING, ENG_OIL_OVERDUE, ENG_OIL_SLUDGE,),
        )

    @Rule(
        Observation(name=ENG_MISFIRE_CODE),
        Observation(name=ENG_COMPRESSION_LOW_ONE),
        Symptom(name=ENG_MISFIRE),
        salience=70,
    )
    def r008_eng_burnt_valve(self):
        """R008: Burnt or leaking exhaust valve (high)."""
        self.conclude(
            "R008",
            "ENG_BURNT_VALVE",
            70,
            (ENG_MISFIRE_CODE, ENG_COMPRESSION_LOW_ONE, ENG_MISFIRE,),
        )

    @Rule(
        Symptom(name=ENG_ROUGH_IDLE),
        Symptom(name=ENG_STALLS_IDLE),
        Observation(name=ENG_VACUUM_LOW),
        salience=55,
    )
    def r009_eng_vacuum_leak(self):
        """R009: Intake vacuum leak (medium)."""
        self.conclude(
            "R009",
            "ENG_VACUUM_LEAK",
            55,
            (ENG_ROUGH_IDLE, ENG_STALLS_IDLE, ENG_VACUUM_LOW,),
        )

    @Rule(
        Observation(name=ENG_OIL_SLUDGE),
        Observation(name=ENG_OIL_OVERDUE),
        Symptom(name=ENG_OIL_LIGHT),
        salience=65,
    )
    def r010_eng_oil_sludge_buildup(self):
        """R010: Oil sludge build-up (medium)."""
        self.conclude(
            "R010",
            "ENG_OIL_SLUDGE_BUILDUP",
            65,
            (ENG_OIL_SLUDGE, ENG_OIL_OVERDUE, ENG_OIL_LIGHT,),
        )

    @Rule(
        Symptom(name=ENG_OIL_CONSUMPTION),
        Symptom(name=ENG_LOW_POWER),
        Symptom(name=ENG_HIGH_FUEL_USE),
        Symptom(name=ENG_ROUGH_IDLE),
        salience=45,
    )
    def r011_eng_worn_engine(self):
        """R011: General engine wear (high mileage) (medium)."""
        self.conclude(
            "R011",
            "ENG_WORN_ENGINE",
            45,
            (ENG_OIL_CONSUMPTION, ENG_LOW_POWER, ENG_HIGH_FUEL_USE, ENG_ROUGH_IDLE,),
        )

    @Rule(
        Symptom(name=ENG_CRANKS_NO_START),
        Observation(name=ENG_CAM_CODE),
        Symptom(name=ENG_CHECK_LIGHT),
        salience=92,
    )
    def r012_eng_timing_jumped(self):
        """R012: Timing belt or chain jumped a tooth (critical)."""
        self.conclude(
            "R012",
            "ENG_TIMING_JUMPED",
            92,
            (ENG_CRANKS_NO_START, ENG_CAM_CODE, ENG_CHECK_LIGHT,),
        )

    @Rule(
        Observation(name=ENG_OIL_LEAK_VISIBLE),
        Observation(name=ENG_OIL_LEVEL_LOW),
        Symptom(name=ENG_OIL_CONSUMPTION),
        salience=50,
    )
    def r013_eng_oil_leak_gasket(self):
        """R013: Leaking valve cover or crank seal (low)."""
        self.conclude(
            "R013",
            "ENG_OIL_LEAK_GASKET",
            50,
            (ENG_OIL_LEAK_VISIBLE, ENG_OIL_LEVEL_LOW, ENG_OIL_CONSUMPTION,),
        )

    @Rule(
        Symptom(name=ENG_STALLS_IDLE),
        Symptom(name=ENG_ROUGH_IDLE),
        Symptom(name=ENG_CHECK_LIGHT),
        Symptom(name=ENG_HESITATION),
        salience=40,
    )
    def r014_eng_idle_control_fault(self):
        """R014: Idle control or throttle body fault (low)."""
        self.conclude(
            "R014",
            "ENG_IDLE_CONTROL_FAULT",
            40,
            (ENG_STALLS_IDLE, ENG_ROUGH_IDLE, ENG_CHECK_LIGHT, ENG_HESITATION,),
        )

    @Rule(
        Symptom(name=ENG_BLACK_SMOKE),
        Symptom(name=ENG_HIGH_FUEL_USE),
        Symptom(name=ENG_CHECK_LIGHT),
        Symptom(name=ENG_HESITATION),
        salience=45,
    )
    def r015_eng_rich_mixture(self):
        """R015: Engine running rich (medium)."""
        self.conclude(
            "R015",
            "ENG_RICH_MIXTURE",
            45,
            (ENG_BLACK_SMOKE, ENG_HIGH_FUEL_USE, ENG_CHECK_LIGHT, ENG_HESITATION,),
        )
