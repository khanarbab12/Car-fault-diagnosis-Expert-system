"""Cooling System rules (10 rules): R046 to R055.

Overheating and slow warm-up: thermostat, hoses, radiator, pump, fans, sensor and gasket-related coolant faults.

Each rule asserts a ``Diagnosis`` by calling ``self.conclude(...)``, which also records
the rule id, diagnosis code, salience and conditions for the explanation facility.
"""

# Rule declarations use the project-local, dependency-free matcher.
from engine.fact_definitions import Observation, Symptom
from engine.rule_engine import Rule
from knowledge_base.facts import (
    COO_BELT_SLIPPING,
    COO_CAP_WEAK,
    COO_COLD_SPOTS,
    COO_COMBUSTION_GAS,
    COO_COOLANT_LOSS,
    COO_COOLANT_RUSTY,
    COO_FAN_CLUTCH_FREE,
    COO_FAN_NOISY,
    COO_FAN_NOT_RUNNING,
    COO_FINS_BLOCKED,
    COO_GAUGE_ERRATIC,
    COO_GAUGE_HIGH,
    COO_GAUGE_LOW,
    COO_HEATER_COLD,
    COO_HOSE_BAD,
    COO_LEVEL_LOW,
    COO_OVERHEAT_HIGHWAY,
    COO_OVERHEAT_IDLE,
    COO_OVERHEATING,
    COO_PUDDLE,
    COO_PUMP_LEAK,
    COO_PUMP_PLAY,
    COO_RADIATOR_LEAK,
    COO_STEAM_HOOD,
    COO_SWEET_SMELL,
    COO_TEMP_SENSOR_CODE,
    COO_THERMOSTAT_CLOSED,
    COO_THERMOSTAT_OPEN,
    COO_WARNING_LIGHT,
    COO_WHINE_FRONT,
)


class CoolingRules:
    """Cooling System knowledge (10 rules)."""

    @Rule(
        Symptom(name=COO_OVERHEATING),
        Symptom(name=COO_GAUGE_HIGH),
        Observation(name=COO_THERMOSTAT_CLOSED),
        salience=88,
    )
    def r046_coo_thermostat_stuck_closed(self):
        """R046: Thermostat stuck closed (high)."""
        self.conclude(
            "R046",
            "COO_THERMOSTAT_STUCK_CLOSED",
            88,
            (COO_OVERHEATING, COO_GAUGE_HIGH, COO_THERMOSTAT_CLOSED,),
        )

    @Rule(
        Symptom(name=COO_GAUGE_LOW),
        Symptom(name=COO_HEATER_COLD),
        Observation(name=COO_THERMOSTAT_OPEN),
        salience=40,
    )
    def r047_coo_thermostat_stuck_open(self):
        """R047: Thermostat stuck open (low)."""
        self.conclude(
            "R047",
            "COO_THERMOSTAT_STUCK_OPEN",
            40,
            (COO_GAUGE_LOW, COO_HEATER_COLD, COO_THERMOSTAT_OPEN,),
        )

    @Rule(
        Observation(name=COO_LEVEL_LOW),
        Observation(name=COO_HOSE_BAD),
        Observation(name=COO_PUDDLE),
        Symptom(name=COO_SWEET_SMELL),
        salience=75,
    )
    def r048_coo_hose_leak(self):
        """R048: Leaking or deteriorated coolant hose (high)."""
        self.conclude(
            "R048",
            "COO_HOSE_LEAK",
            75,
            (COO_LEVEL_LOW, COO_HOSE_BAD, COO_PUDDLE, COO_SWEET_SMELL,),
        )

    @Rule(
        Observation(name=COO_RADIATOR_LEAK),
        Observation(name=COO_CAP_WEAK),
        Symptom(name=COO_WARNING_LIGHT),
        salience=75,
    )
    def r049_coo_radiator_pressure_loss(self):
        """R049: Radiator leak or failed cap (pressure loss) (high)."""
        self.conclude(
            "R049",
            "COO_RADIATOR_PRESSURE_LOSS",
            75,
            (COO_RADIATOR_LEAK, COO_CAP_WEAK, COO_WARNING_LIGHT,),
        )

    @Rule(
        Observation(name=COO_PUMP_LEAK),
        Observation(name=COO_PUMP_PLAY),
        Symptom(name=COO_WHINE_FRONT),
        Observation(name=COO_BELT_SLIPPING),
        salience=85,
    )
    def r050_coo_water_pump_failure(self):
        """R050: Failing water pump (high)."""
        self.conclude(
            "R050",
            "COO_WATER_PUMP_FAILURE",
            85,
            (COO_PUMP_LEAK, COO_PUMP_PLAY, COO_WHINE_FRONT, COO_BELT_SLIPPING,),
        )

    @Rule(
        Observation(name=COO_FAN_NOT_RUNNING),
        Symptom(name=COO_OVERHEAT_IDLE),
        Symptom(name=COO_GAUGE_HIGH),
        salience=80,
    )
    def r051_coo_electric_fan_failure(self):
        """R051: Electric cooling fan not working (high)."""
        self.conclude(
            "R051",
            "COO_ELECTRIC_FAN_FAILURE",
            80,
            (COO_FAN_NOT_RUNNING, COO_OVERHEAT_IDLE, COO_GAUGE_HIGH,),
        )

    @Rule(
        Observation(name=COO_FAN_CLUTCH_FREE),
        Symptom(name=COO_OVERHEAT_IDLE),
        Symptom(name=COO_FAN_NOISY),
        salience=65,
    )
    def r052_coo_fan_clutch_failure(self):
        """R052: Failing fan clutch (medium)."""
        self.conclude(
            "R052",
            "COO_FAN_CLUTCH_FAILURE",
            65,
            (COO_FAN_CLUTCH_FREE, COO_OVERHEAT_IDLE, COO_FAN_NOISY,),
        )

    @Rule(
        Observation(name=COO_COLD_SPOTS),
        Observation(name=COO_FINS_BLOCKED),
        Symptom(name=COO_OVERHEAT_HIGHWAY),
        Observation(name=COO_COOLANT_RUSTY),
        salience=70,
    )
    def r053_coo_radiator_blocked(self):
        """R053: Blocked radiator (high)."""
        self.conclude(
            "R053",
            "COO_RADIATOR_BLOCKED",
            70,
            (COO_COLD_SPOTS, COO_FINS_BLOCKED, COO_OVERHEAT_HIGHWAY, COO_COOLANT_RUSTY,),
        )

    @Rule(
        Observation(name=COO_TEMP_SENSOR_CODE),
        Symptom(name=COO_GAUGE_ERRATIC),
        Observation(name=COO_FAN_NOT_RUNNING),
        salience=55,
    )
    def r054_coo_temp_sensor_fault(self):
        """R054: Faulty coolant temperature sensor (medium)."""
        self.conclude(
            "R054",
            "COO_TEMP_SENSOR_FAULT",
            55,
            (COO_TEMP_SENSOR_CODE, COO_GAUGE_ERRATIC, COO_FAN_NOT_RUNNING,),
        )

    @Rule(
        Observation(name=COO_COMBUSTION_GAS),
        Symptom(name=COO_COOLANT_LOSS),
        Symptom(name=COO_OVERHEATING),
        Symptom(name=COO_STEAM_HOOD),
        salience=90,
    )
    def r055_coo_head_gasket_coolant_path(self):
        """R055: Combustion gas in cooling system (critical)."""
        self.conclude(
            "R055",
            "COO_HEAD_GASKET_COOLANT_PATH",
            90,
            (COO_COMBUSTION_GAS, COO_COOLANT_LOSS, COO_OVERHEATING, COO_STEAM_HOOD,),
        )
