"""Battery & Charging rules (10 rules): R016 to R025.

Battery condition, terminals, alternator output, belt drive and electrical drain.

Each rule asserts a ``Diagnosis`` by calling ``self.conclude(...)``, which also records
the rule id, diagnosis code, salience and conditions for the explanation facility.
"""

# Rule declarations use the project-local, dependency-free matcher.
from engine.fact_definitions import Observation, Symptom
from engine.rule_engine import Rule
from knowledge_base.facts import (
    BAT_AFTER_JUMP_OK,
    BAT_ALT_OUTPUT_ZERO,
    BAT_ALT_WHINE,
    BAT_BATTERY_LIGHT,
    BAT_BELT_LOOSE,
    BAT_BURNING_SMELL,
    BAT_CABLES_HOT,
    BAT_CLICKING_NO_CRANK,
    BAT_DIES_DRIVING,
    BAT_DIES_OVERNIGHT,
    BAT_DIM_HEADLIGHTS,
    BAT_ELECTRICAL_FLICKER,
    BAT_ELECTROLYTE_LOW,
    BAT_GROUND_CORRODED,
    BAT_HOT_CLIMATE,
    BAT_LOAD_TEST_FAIL,
    BAT_LOOSE_TERMINAL,
    BAT_NEEDS_JUMP,
    BAT_NO_DASH_LIGHTS,
    BAT_OLD,
    BAT_PARASITIC_DRAIN,
    BAT_RADIO_RESETS,
    BAT_SHORT_TRIPS,
    BAT_SLOW_CRANK,
    BAT_SWOLLEN,
    BAT_TERMINAL_CORROSION,
    BAT_VOLTAGE_HIGH_RUNNING,
    BAT_VOLTAGE_LOW_OFF,
    BAT_VOLTAGE_LOW_RUNNING,
    BAT_WINDOWS_SLOW,
)


class BatteryRules:
    """Battery & Charging knowledge (10 rules)."""

    @Rule(
        Symptom(name=BAT_SLOW_CRANK),
        Observation(name=BAT_OLD),
        Observation(name=BAT_LOAD_TEST_FAIL),
        Observation(name=BAT_VOLTAGE_LOW_OFF),
        salience=75,
    )
    def r016_bat_weak_old_battery(self):
        """R016: Weak, aged battery (medium)."""
        self.conclude(
            "R016",
            "BAT_WEAK_OLD_BATTERY",
            75,
            (BAT_SLOW_CRANK, BAT_OLD, BAT_LOAD_TEST_FAIL, BAT_VOLTAGE_LOW_OFF,),
        )

    @Rule(
        Symptom(name=BAT_CLICKING_NO_CRANK),
        Observation(name=BAT_TERMINAL_CORROSION),
        Symptom(name=BAT_ELECTRICAL_FLICKER),
        salience=60,
    )
    def r017_bat_terminal_corrosion(self):
        """R017: Corroded battery terminals (low)."""
        self.conclude(
            "R017",
            "BAT_TERMINAL_CORROSION",
            60,
            (BAT_CLICKING_NO_CRANK, BAT_TERMINAL_CORROSION, BAT_ELECTRICAL_FLICKER,),
        )

    @Rule(
        Observation(name=BAT_LOOSE_TERMINAL),
        Symptom(name=BAT_RADIO_RESETS),
        Symptom(name=BAT_NO_DASH_LIGHTS),
        salience=55,
    )
    def r018_bat_loose_terminal(self):
        """R018: Loose battery terminal clamp (low)."""
        self.conclude(
            "R018",
            "BAT_LOOSE_TERMINAL",
            55,
            (BAT_LOOSE_TERMINAL, BAT_RADIO_RESETS, BAT_NO_DASH_LIGHTS,),
        )

    @Rule(
        Symptom(name=BAT_BATTERY_LIGHT),
        Observation(name=BAT_VOLTAGE_LOW_RUNNING),
        Observation(name=BAT_ALT_OUTPUT_ZERO),
        Symptom(name=BAT_DIES_DRIVING),
        salience=90,
    )
    def r019_bat_alternator_failure(self):
        """R019: Failed alternator (high)."""
        self.conclude(
            "R019",
            "BAT_ALTERNATOR_FAILURE",
            90,
            (BAT_BATTERY_LIGHT, BAT_VOLTAGE_LOW_RUNNING, BAT_ALT_OUTPUT_ZERO, BAT_DIES_DRIVING,),
        )

    @Rule(
        Symptom(name=BAT_ALT_WHINE),
        Observation(name=BAT_BELT_LOOSE),
        Symptom(name=BAT_DIM_HEADLIGHTS),
        salience=65,
    )
    def r020_bat_alternator_belt_slip(self):
        """R020: Slipping alternator belt (medium)."""
        self.conclude(
            "R020",
            "BAT_ALTERNATOR_BELT_SLIP",
            65,
            (BAT_ALT_WHINE, BAT_BELT_LOOSE, BAT_DIM_HEADLIGHTS,),
        )

    @Rule(
        Observation(name=BAT_VOLTAGE_HIGH_RUNNING),
        Observation(name=BAT_SWOLLEN),
        Symptom(name=BAT_BURNING_SMELL),
        Observation(name=BAT_ELECTROLYTE_LOW),
        salience=85,
    )
    def r021_bat_overcharging_regulator(self):
        """R021: Overcharging (voltage regulator fault) (critical)."""
        self.conclude(
            "R021",
            "BAT_OVERCHARGING_REGULATOR",
            85,
            (BAT_VOLTAGE_HIGH_RUNNING, BAT_SWOLLEN, BAT_BURNING_SMELL, BAT_ELECTROLYTE_LOW,),
        )

    @Rule(
        Symptom(name=BAT_DIES_OVERNIGHT),
        Observation(name=BAT_PARASITIC_DRAIN),
        Observation(name=BAT_AFTER_JUMP_OK),
        salience=70,
    )
    def r022_bat_parasitic_drain(self):
        """R022: Parasitic battery drain (medium)."""
        self.conclude(
            "R022",
            "BAT_PARASITIC_DRAIN",
            70,
            (BAT_DIES_OVERNIGHT, BAT_PARASITIC_DRAIN, BAT_AFTER_JUMP_OK,),
        )

    @Rule(
        Observation(name=BAT_SHORT_TRIPS),
        Symptom(name=BAT_NEEDS_JUMP),
        Observation(name=BAT_HOT_CLIMATE),
        salience=50,
    )
    def r023_bat_sulfation_short_trips(self):
        """R023: Sulfated battery from short trips (low)."""
        self.conclude(
            "R023",
            "BAT_SULFATION_SHORT_TRIPS",
            50,
            (BAT_SHORT_TRIPS, BAT_NEEDS_JUMP, BAT_HOT_CLIMATE,),
        )

    @Rule(
        Observation(name=BAT_CABLES_HOT),
        Symptom(name=BAT_SLOW_CRANK),
        Observation(name=BAT_GROUND_CORRODED),
        Symptom(name=BAT_WINDOWS_SLOW),
        salience=60,
    )
    def r024_bat_starter_cable_resistance(self):
        """R024: High resistance in battery cables or ground (medium)."""
        self.conclude(
            "R024",
            "BAT_STARTER_CABLE_RESISTANCE",
            60,
            (BAT_CABLES_HOT, BAT_SLOW_CRANK, BAT_GROUND_CORRODED, BAT_WINDOWS_SLOW,),
        )

    @Rule(
        Observation(name=BAT_LOAD_TEST_FAIL),
        Observation(name=BAT_VOLTAGE_LOW_OFF),
        Symptom(name=BAT_BURNING_SMELL),
        salience=60,
    )
    def r025_bat_cell_short(self):
        """R025: Internally shorted battery cell (high)."""
        self.conclude(
            "R025",
            "BAT_CELL_SHORT",
            60,
            (BAT_LOAD_TEST_FAIL, BAT_VOLTAGE_LOW_OFF, BAT_BURNING_SMELL,),
        )
