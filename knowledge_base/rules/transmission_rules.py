"""Transmission & Clutch rules (10 rules): R066 to R075.

Automatic and manual gearbox faults, fluid condition, sensors, clutch and linkage.

Each rule asserts a ``Diagnosis`` by calling ``self.conclude(...)``, which also records
the rule id, diagnosis code, salience and conditions for the explanation facility.
"""

# Rule declarations use the project-local, dependency-free matcher.
from engine.fact_definitions import Observation, Symptom
from engine.rule_engine import Rule
from knowledge_base.facts import (
    TRN_BURNING_SMELL,
    TRN_CLUNK_ENGAGE,
    TRN_CLUTCH_HYD_LEAK,
    TRN_CLUTCH_SLIP,
    TRN_CLUTCH_STIFF,
    TRN_DELAYED_ENGAGE,
    TRN_DISC_THIN,
    TRN_FILTER_OLD,
    TRN_FLUID_BURNT,
    TRN_FLUID_LEAK,
    TRN_FLUID_LOW,
    TRN_FLUID_METAL,
    TRN_FLYWHEEL_SPOTS,
    TRN_GRINDING_SHIFT,
    TRN_HARSH_SHIFT,
    TRN_LIMP_MODE,
    TRN_LINE_PRESSURE_LOW,
    TRN_LINKAGE_WORN,
    TRN_MOUNT_WORN,
    TRN_NO_REVERSE,
    TRN_PAN_GASKET,
    TRN_POPS_OUT,
    TRN_RATIO_CODE,
    TRN_RELEASE_NOISE,
    TRN_SHUDDER,
    TRN_SLIPPING,
    TRN_SOLENOID_CODE,
    TRN_SPEED_SENSOR_CODE,
    TRN_TCC_CODE,
    TRN_WHINE_GEAR,
)


class TransmissionRules:
    """Transmission & Clutch knowledge (10 rules)."""

    @Rule(
        Symptom(name=TRN_SLIPPING),
        Observation(name=TRN_FLUID_LOW),
        Observation(name=TRN_FLUID_LEAK),
        Observation(name=TRN_PAN_GASKET),
        salience=80,
    )
    def r066_trn_low_fluid_leak(self):
        """R066: Low transmission fluid due to leak (high)."""
        self.conclude(
            "R066",
            "TRN_LOW_FLUID_LEAK",
            80,
            (TRN_SLIPPING, TRN_FLUID_LOW, TRN_FLUID_LEAK, TRN_PAN_GASKET,),
        )

    @Rule(
        Observation(name=TRN_FLUID_BURNT),
        Observation(name=TRN_FLUID_METAL),
        Symptom(name=TRN_SLIPPING),
        Symptom(name=TRN_DELAYED_ENGAGE),
        salience=90,
    )
    def r067_trn_clutch_pack_wear(self):
        """R067: Worn automatic transmission clutch packs (critical)."""
        self.conclude(
            "R067",
            "TRN_CLUTCH_PACK_WEAR",
            90,
            (TRN_FLUID_BURNT, TRN_FLUID_METAL, TRN_SLIPPING, TRN_DELAYED_ENGAGE,),
        )

    @Rule(
        Symptom(name=TRN_HARSH_SHIFT),
        Observation(name=TRN_SOLENOID_CODE),
        Symptom(name=TRN_LIMP_MODE),
        salience=70,
    )
    def r068_trn_solenoid_fault(self):
        """R068: Faulty shift solenoid (medium)."""
        self.conclude(
            "R068",
            "TRN_SOLENOID_FAULT",
            70,
            (TRN_HARSH_SHIFT, TRN_SOLENOID_CODE, TRN_LIMP_MODE,),
        )

    @Rule(
        Symptom(name=TRN_SHUDDER),
        Observation(name=TRN_TCC_CODE),
        Observation(name=TRN_FILTER_OLD),
        salience=65,
    )
    def r069_trn_torque_converter_lockup(self):
        """R069: Torque converter lock-up fault (medium)."""
        self.conclude(
            "R069",
            "TRN_TORQUE_CONVERTER_LOCKUP",
            65,
            (TRN_SHUDDER, TRN_TCC_CODE, TRN_FILTER_OLD,),
        )

    @Rule(
        Observation(name=TRN_SPEED_SENSOR_CODE),
        Observation(name=TRN_RATIO_CODE),
        Symptom(name=TRN_LIMP_MODE),
        salience=55,
    )
    def r070_trn_speed_sensor_fault(self):
        """R070: Transmission speed sensor fault (medium)."""
        self.conclude(
            "R070",
            "TRN_SPEED_SENSOR_FAULT",
            55,
            (TRN_SPEED_SENSOR_CODE, TRN_RATIO_CODE, TRN_LIMP_MODE,),
        )

    @Rule(
        Symptom(name=TRN_CLUTCH_SLIP),
        Observation(name=TRN_DISC_THIN),
        Observation(name=TRN_FLYWHEEL_SPOTS),
        Symptom(name=TRN_BURNING_SMELL),
        salience=85,
    )
    def r071_trn_clutch_worn(self):
        """R071: Worn clutch (high)."""
        self.conclude(
            "R071",
            "TRN_CLUTCH_WORN",
            85,
            (TRN_CLUTCH_SLIP, TRN_DISC_THIN, TRN_FLYWHEEL_SPOTS, TRN_BURNING_SMELL,),
        )

    @Rule(
        Observation(name=TRN_RELEASE_NOISE),
        Symptom(name=TRN_CLUTCH_STIFF),
        Symptom(name=TRN_WHINE_GEAR),
        salience=60,
    )
    def r072_trn_release_bearing_fault(self):
        """R072: Faulty clutch release bearing (medium)."""
        self.conclude(
            "R072",
            "TRN_RELEASE_BEARING_FAULT",
            60,
            (TRN_RELEASE_NOISE, TRN_CLUTCH_STIFF, TRN_WHINE_GEAR,),
        )

    @Rule(
        Symptom(name=TRN_GRINDING_SHIFT),
        Observation(name=TRN_CLUTCH_HYD_LEAK),
        Symptom(name=TRN_CLUTCH_STIFF),
        salience=70,
    )
    def r073_trn_clutch_hydraulic_fault(self):
        """R073: Clutch hydraulic leak (high)."""
        self.conclude(
            "R073",
            "TRN_CLUTCH_HYDRAULIC_FAULT",
            70,
            (TRN_GRINDING_SHIFT, TRN_CLUTCH_HYD_LEAK, TRN_CLUTCH_STIFF,),
        )

    @Rule(
        Observation(name=TRN_LINKAGE_WORN),
        Observation(name=TRN_MOUNT_WORN),
        Symptom(name=TRN_CLUNK_ENGAGE),
        Symptom(name=TRN_POPS_OUT),
        salience=50,
    )
    def r074_trn_linkage_or_mount_wear(self):
        """R074: Worn shift linkage or transmission mount (low)."""
        self.conclude(
            "R074",
            "TRN_LINKAGE_OR_MOUNT_WEAR",
            50,
            (TRN_LINKAGE_WORN, TRN_MOUNT_WORN, TRN_CLUNK_ENGAGE, TRN_POPS_OUT,),
        )

    @Rule(
        Observation(name=TRN_LINE_PRESSURE_LOW),
        Symptom(name=TRN_NO_REVERSE),
        Symptom(name=TRN_WHINE_GEAR),
        salience=85,
    )
    def r075_trn_low_line_pressure(self):
        """R075: Low transmission line pressure (high)."""
        self.conclude(
            "R075",
            "TRN_LOW_LINE_PRESSURE",
            85,
            (TRN_LINE_PRESSURE_LOW, TRN_NO_REVERSE, TRN_WHINE_GEAR,),
        )
