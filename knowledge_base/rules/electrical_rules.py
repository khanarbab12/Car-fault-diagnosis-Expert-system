"""Electrical System rules (10 rules): R076 to R085.

Starter circuit, fuses, relays, lighting, blower, wiring damage, sensor circuits and module communication.

Each rule asserts a ``Diagnosis`` by calling ``self.conclude(...)``, which also records
the rule id, diagnosis code, salience and conditions for the explanation facility.
"""

# Rule declarations use the project-local, dependency-free matcher.
from engine.fact_definitions import Observation, Symptom
from engine.rule_engine import Rule
from knowledge_base.facts import (
    ELE_AC_NO_ENGAGE,
    ELE_BLOWER_DEAD,
    ELE_BULB_BURNT,
    ELE_CLUSTER_FLICKER,
    ELE_COMM_CODE,
    ELE_CONNECTOR_CORRODED,
    ELE_FUSE_BLOWN_FOUND,
    ELE_FUSE_BLOWS,
    ELE_GROUND_CORRODED,
    ELE_HEADLIGHT_OUT,
    ELE_HORN_DEAD,
    ELE_HYPERFLASH,
    ELE_LOCKS_FAULT,
    ELE_MAF_CODE,
    ELE_O2_CODE,
    ELE_PLASTIC_SMELL,
    ELE_RELAY_STUCK,
    ELE_RESISTOR_OPEN,
    ELE_RODENT_DAMAGE,
    ELE_SHORT_TO_GROUND,
    ELE_SOLENOID_CLICK,
    ELE_STARTER_CURRENT_HIGH,
    ELE_STARTER_FREE_SPIN,
    ELE_STARTER_GRIND,
    ELE_SWITCH_FAIL,
    ELE_TPS_CODE,
    ELE_VOLT_DROP_STARTER,
    ELE_WINDOWS_DEAD,
    ELE_WIPERS_SLOW,
    ELE_WIRE_CHAFED,
)


class ElectricalRules:
    """Electrical System knowledge (10 rules)."""

    @Rule(
        Symptom(name=ELE_STARTER_FREE_SPIN),
        Symptom(name=ELE_STARTER_GRIND),
        Observation(name=ELE_STARTER_CURRENT_HIGH),
        salience=82,
    )
    def r076_ele_starter_drive_failure(self):
        """R076: Starter drive (Bendix) failure (high)."""
        self.conclude(
            "R076",
            "ELE_STARTER_DRIVE_FAILURE",
            82,
            (ELE_STARTER_FREE_SPIN, ELE_STARTER_GRIND, ELE_STARTER_CURRENT_HIGH,),
        )

    @Rule(
        Observation(name=ELE_VOLT_DROP_STARTER),
        Observation(name=ELE_SOLENOID_CLICK),
        Observation(name=ELE_CONNECTOR_CORRODED),
        Observation(name=ELE_GROUND_CORRODED),
        salience=65,
    )
    def r077_ele_starter_circuit_resistance(self):
        """R077: High resistance in starter circuit (medium)."""
        self.conclude(
            "R077",
            "ELE_STARTER_CIRCUIT_RESISTANCE",
            65,
            (ELE_VOLT_DROP_STARTER, ELE_SOLENOID_CLICK, ELE_CONNECTOR_CORRODED, ELE_GROUND_CORRODED,),
        )

    @Rule(
        Symptom(name=ELE_FUSE_BLOWS),
        Observation(name=ELE_SHORT_TO_GROUND),
        Observation(name=ELE_WIRE_CHAFED),
        Symptom(name=ELE_PLASTIC_SMELL),
        salience=85,
    )
    def r078_ele_short_circuit_fuse(self):
        """R078: Short circuit blowing a fuse (critical)."""
        self.conclude(
            "R078",
            "ELE_SHORT_CIRCUIT_FUSE",
            85,
            (ELE_FUSE_BLOWS, ELE_SHORT_TO_GROUND, ELE_WIRE_CHAFED, ELE_PLASTIC_SMELL,),
        )

    @Rule(
        Observation(name=ELE_RELAY_STUCK),
        Symptom(name=ELE_HORN_DEAD),
        Symptom(name=ELE_AC_NO_ENGAGE),
        Observation(name=ELE_FUSE_BLOWN_FOUND),
        salience=55,
    )
    def r079_ele_relay_failure(self):
        """R079: Failed relay (medium)."""
        self.conclude(
            "R079",
            "ELE_RELAY_FAILURE",
            55,
            (ELE_RELAY_STUCK, ELE_HORN_DEAD, ELE_AC_NO_ENGAGE, ELE_FUSE_BLOWN_FOUND,),
        )

    @Rule(
        Symptom(name=ELE_HEADLIGHT_OUT),
        Observation(name=ELE_BULB_BURNT),
        Symptom(name=ELE_HYPERFLASH),
        salience=35,
    )
    def r080_ele_bulb_failure(self):
        """R080: Burnt-out bulb (low)."""
        self.conclude(
            "R080",
            "ELE_BULB_FAILURE",
            35,
            (ELE_HEADLIGHT_OUT, ELE_BULB_BURNT, ELE_HYPERFLASH,),
        )

    @Rule(
        Symptom(name=ELE_BLOWER_DEAD),
        Observation(name=ELE_RESISTOR_OPEN),
        Observation(name=ELE_SWITCH_FAIL),
        salience=50,
    )
    def r081_ele_blower_motor_fault(self):
        """R081: Blower motor or resistor fault (low)."""
        self.conclude(
            "R081",
            "ELE_BLOWER_MOTOR_FAULT",
            50,
            (ELE_BLOWER_DEAD, ELE_RESISTOR_OPEN, ELE_SWITCH_FAIL,),
        )

    @Rule(
        Observation(name=ELE_RODENT_DAMAGE),
        Symptom(name=ELE_CLUSTER_FLICKER),
        Observation(name=ELE_WIRE_CHAFED),
        salience=60,
    )
    def r082_ele_rodent_wiring_damage(self):
        """R082: Rodent-damaged wiring (medium)."""
        self.conclude(
            "R082",
            "ELE_RODENT_WIRING_DAMAGE",
            60,
            (ELE_RODENT_DAMAGE, ELE_CLUSTER_FLICKER, ELE_WIRE_CHAFED,),
        )

    @Rule(
        Observation(name=ELE_O2_CODE),
        Observation(name=ELE_MAF_CODE),
        Observation(name=ELE_TPS_CODE),
        salience=60,
    )
    def r083_ele_sensor_circuit_fault(self):
        """R083: Shared sensor circuit or ground fault (medium)."""
        self.conclude(
            "R083",
            "ELE_SENSOR_CIRCUIT_FAULT",
            60,
            (ELE_O2_CODE, ELE_MAF_CODE, ELE_TPS_CODE,),
        )

    @Rule(
        Observation(name=ELE_COMM_CODE),
        Symptom(name=ELE_WINDOWS_DEAD),
        Symptom(name=ELE_LOCKS_FAULT),
        salience=70,
    )
    def r084_ele_module_communication_fault(self):
        """R084: Module or CAN bus communication fault (high)."""
        self.conclude(
            "R084",
            "ELE_MODULE_COMMUNICATION_FAULT",
            70,
            (ELE_COMM_CODE, ELE_WINDOWS_DEAD, ELE_LOCKS_FAULT,),
        )

    @Rule(
        Symptom(name=ELE_WIPERS_SLOW),
        Observation(name=ELE_GROUND_CORRODED),
        Observation(name=ELE_SWITCH_FAIL),
        salience=45,
    )
    def r085_ele_wiper_motor_or_ground_fault(self):
        """R085: Wiper motor, switch or ground fault (low)."""
        self.conclude(
            "R085",
            "ELE_WIPER_MOTOR_OR_GROUND_FAULT",
            45,
            (ELE_WIPERS_SLOW, ELE_GROUND_CORRODED, ELE_SWITCH_FAIL,),
        )
