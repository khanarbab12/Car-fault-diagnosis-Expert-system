"""Exhaust & Emissions rules (8 rules): R086 to R093.

Muffler, catalytic converter, manifold, flex pipe, hangers, EGR and diesel particulate filter.

Each rule asserts a ``Diagnosis`` by calling ``self.conclude(...)``, which also records
the rule id, diagnosis code, salience and conditions for the explanation facility.
"""

# Rule declarations use the project-local, dependency-free matcher.
from engine.fact_definitions import Observation, Symptom
from engine.rule_engine import Rule
from knowledge_base.facts import (
    EXH_BACKPRESSURE_HIGH,
    EXH_CAT_CODE,
    EXH_CAT_DISCOLORED,
    EXH_CAT_RATTLE,
    EXH_DPF_CODE,
    EXH_DPF_PRESSURE,
    EXH_DRONE,
    EXH_EGR_CODE,
    EXH_EGR_STUCK,
    EXH_FAILED_EMISSIONS,
    EXH_FLEX_CRACKED,
    EXH_FUMES_CABIN,
    EXH_GLOWING,
    EXH_HANGER_BROKEN,
    EXH_HISSING,
    EXH_LOUD_RUMBLE,
    EXH_MANIFOLD_CRACK,
    EXH_MANIFOLD_GASKET,
    EXH_MUFFLER_LOOSE,
    EXH_O2_MIRROR,
    EXH_POWER_LOSS,
    EXH_RATTLE,
    EXH_ROTTEN_EGG,
    EXH_RUST_HOLE,
    EXH_SMOKE_TEST_LEAK,
    EXH_STALL_LOAD,
    EXH_TAILPIPE_SOOTY,
    EXH_TICKING_COLD,
    EXH_VIBRATION,
    EXH_WHITE_VAPOR,
)


class ExhaustRules:
    """Exhaust & Emissions knowledge (8 rules)."""

    @Rule(
        Symptom(name=EXH_LOUD_RUMBLE),
        Observation(name=EXH_RUST_HOLE),
        Symptom(name=EXH_DRONE),
        Symptom(name=EXH_WHITE_VAPOR),
        salience=50,
    )
    def r086_exh_muffler_rusted(self):
        """R086: Rusted-through muffler (low)."""
        self.conclude(
            "R086",
            "EXH_MUFFLER_RUSTED",
            50,
            (EXH_LOUD_RUMBLE, EXH_RUST_HOLE, EXH_DRONE, EXH_WHITE_VAPOR,),
        )

    @Rule(
        Symptom(name=EXH_POWER_LOSS),
        Observation(name=EXH_BACKPRESSURE_HIGH),
        Symptom(name=EXH_GLOWING),
        Observation(name=EXH_CAT_RATTLE),
        salience=90,
    )
    def r087_exh_catalyst_blocked(self):
        """R087: Blocked catalytic converter (high)."""
        self.conclude(
            "R087",
            "EXH_CATALYST_BLOCKED",
            90,
            (EXH_POWER_LOSS, EXH_BACKPRESSURE_HIGH, EXH_GLOWING, EXH_CAT_RATTLE,),
        )

    @Rule(
        Observation(name=EXH_CAT_CODE),
        Observation(name=EXH_O2_MIRROR),
        Symptom(name=EXH_ROTTEN_EGG),
        Observation(name=EXH_CAT_DISCOLORED),
        salience=60,
    )
    def r088_exh_catalyst_degraded(self):
        """R088: Degraded catalytic converter (medium)."""
        self.conclude(
            "R088",
            "EXH_CATALYST_DEGRADED",
            60,
            (EXH_CAT_CODE, EXH_O2_MIRROR, EXH_ROTTEN_EGG, EXH_CAT_DISCOLORED,),
        )

    @Rule(
        Symptom(name=EXH_TICKING_COLD),
        Observation(name=EXH_MANIFOLD_GASKET),
        Observation(name=EXH_MANIFOLD_CRACK),
        salience=70,
    )
    def r089_exh_manifold_leak(self):
        """R089: Exhaust manifold leak (medium)."""
        self.conclude(
            "R089",
            "EXH_MANIFOLD_LEAK",
            70,
            (EXH_TICKING_COLD, EXH_MANIFOLD_GASKET, EXH_MANIFOLD_CRACK,),
        )

    @Rule(
        Observation(name=EXH_FLEX_CRACKED),
        Symptom(name=EXH_HISSING),
        Symptom(name=EXH_FUMES_CABIN),
        Observation(name=EXH_SMOKE_TEST_LEAK),
        salience=85,
    )
    def r090_exh_flex_pipe_leak(self):
        """R090: Cracked exhaust flex pipe (high)."""
        self.conclude(
            "R090",
            "EXH_FLEX_PIPE_LEAK",
            85,
            (EXH_FLEX_CRACKED, EXH_HISSING, EXH_FUMES_CABIN, EXH_SMOKE_TEST_LEAK,),
        )

    @Rule(
        Observation(name=EXH_HANGER_BROKEN),
        Symptom(name=EXH_RATTLE),
        Symptom(name=EXH_VIBRATION),
        Observation(name=EXH_MUFFLER_LOOSE),
        salience=40,
    )
    def r091_exh_hanger_or_baffle_failure(self):
        """R091: Broken exhaust hanger or loose baffle (low)."""
        self.conclude(
            "R091",
            "EXH_HANGER_OR_BAFFLE_FAILURE",
            40,
            (EXH_HANGER_BROKEN, EXH_RATTLE, EXH_VIBRATION, EXH_MUFFLER_LOOSE,),
        )

    @Rule(
        Observation(name=EXH_EGR_CODE),
        Observation(name=EXH_EGR_STUCK),
        Symptom(name=EXH_STALL_LOAD),
        salience=60,
    )
    def r092_exh_egr_valve_stuck(self):
        """R092: Stuck EGR valve (medium)."""
        self.conclude(
            "R092",
            "EXH_EGR_VALVE_STUCK",
            60,
            (EXH_EGR_CODE, EXH_EGR_STUCK, EXH_STALL_LOAD,),
        )

    @Rule(
        Observation(name=EXH_DPF_CODE),
        Observation(name=EXH_DPF_PRESSURE),
        Observation(name=EXH_TAILPIPE_SOOTY),
        Symptom(name=EXH_FAILED_EMISSIONS),
        salience=75,
    )
    def r093_exh_dpf_blocked(self):
        """R093: Blocked diesel particulate filter (high)."""
        self.conclude(
            "R093",
            "EXH_DPF_BLOCKED",
            75,
            (EXH_DPF_CODE, EXH_DPF_PRESSURE, EXH_TAILPIPE_SOOTY, EXH_FAILED_EMISSIONS,),
        )
