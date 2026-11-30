"""Suspension & Steering rules (7 rules): R094 to R100.

Shocks, joints, tie rods, bearings, CV joints, springs and power steering.

Each rule asserts a ``Diagnosis`` by calling ``self.conclude(...)``, which also records
the rule id, diagnosis code, salience and conditions for the explanation facility.
"""

# Rule declarations use the project-local, dependency-free matcher.
from engine.fact_definitions import Observation, Symptom
from engine.rule_engine import Rule
from knowledge_base.facts import (
    SUS_ALIGNMENT_OUT,
    SUS_BALL_JOINT_PLAY,
    SUS_BEARING_NOISE_TURN,
    SUS_BEARING_PLAY,
    SUS_BODY_ROLL,
    SUS_BOUNCE_FAIL,
    SUS_BOUNCY,
    SUS_BUSHING_CRACKED,
    SUS_CLUNK_BUMPS,
    SUS_CV_BOOT_TORN,
    SUS_HARD_STEERING,
    SUS_MOUNT_WORN,
    SUS_NOSE_DIVE,
    SUS_PS_BELT_SLIP,
    SUS_PS_LEAK,
    SUS_PS_WHINE,
    SUS_PULLS_SIDE,
    SUS_SAGGING,
    SUS_SPRING_BROKEN,
    SUS_SQUEAK,
    SUS_STEERING_PLAY,
    SUS_STRUT_LEAK,
    SUS_SWAY_LINK_LOOSE,
    SUS_TIE_ROD_PLAY,
    SUS_TIRE_CUPPING,
    SUS_TURN_CLICK,
    SUS_UNEVEN_WEAR,
    SUS_WANDER,
    SUS_WHEEL_VIBRATION,
    SUS_WHEEL_WOBBLE,
)


class SuspensionRules:
    """Suspension & Steering knowledge (7 rules)."""

    @Rule(
        Symptom(name=SUS_BOUNCY),
        Observation(name=SUS_STRUT_LEAK),
        Observation(name=SUS_BOUNCE_FAIL),
        Symptom(name=SUS_NOSE_DIVE),
        Observation(name=SUS_MOUNT_WORN),
        salience=70,
    )
    def r094_sus_worn_shocks(self):
        """R094: Worn shock absorbers or strut mounts (medium)."""
        self.conclude(
            "R094",
            "SUS_WORN_SHOCKS",
            70,
            (SUS_BOUNCY, SUS_STRUT_LEAK, SUS_BOUNCE_FAIL, SUS_NOSE_DIVE, SUS_MOUNT_WORN,),
        )

    @Rule(
        Symptom(name=SUS_CLUNK_BUMPS),
        Observation(name=SUS_BALL_JOINT_PLAY),
        Observation(name=SUS_BUSHING_CRACKED),
        Observation(name=SUS_SWAY_LINK_LOOSE),
        Symptom(name=SUS_WANDER),
        salience=85,
    )
    def r095_sus_ball_joint_bushing_wear(self):
        """R095: Worn ball joints, bushings or sway bar links (high)."""
        self.conclude(
            "R095",
            "SUS_BALL_JOINT_BUSHING_WEAR",
            85,
            (SUS_CLUNK_BUMPS, SUS_BALL_JOINT_PLAY, SUS_BUSHING_CRACKED, SUS_SWAY_LINK_LOOSE, SUS_WANDER,),
        )

    @Rule(
        Symptom(name=SUS_STEERING_PLAY),
        Observation(name=SUS_TIE_ROD_PLAY),
        Observation(name=SUS_ALIGNMENT_OUT),
        Symptom(name=SUS_UNEVEN_WEAR),
        Symptom(name=SUS_PULLS_SIDE),
        salience=80,
    )
    def r096_sus_tie_rod_alignment(self):
        """R096: Worn tie rod ends and misalignment (high)."""
        self.conclude(
            "R096",
            "SUS_TIE_ROD_ALIGNMENT",
            80,
            (SUS_STEERING_PLAY, SUS_TIE_ROD_PLAY, SUS_ALIGNMENT_OUT, SUS_UNEVEN_WEAR, SUS_PULLS_SIDE,),
        )

    @Rule(
        Observation(name=SUS_BEARING_PLAY),
        Observation(name=SUS_WHEEL_WOBBLE),
        Symptom(name=SUS_WHEEL_VIBRATION),
        Observation(name=SUS_BEARING_NOISE_TURN),
        Observation(name=SUS_TIRE_CUPPING),
        salience=90,
    )
    def r097_sus_wheel_bearing_failure(self):
        """R097: Failing wheel bearing (high)."""
        self.conclude(
            "R097",
            "SUS_WHEEL_BEARING_FAILURE",
            90,
            (SUS_BEARING_PLAY, SUS_WHEEL_WOBBLE, SUS_WHEEL_VIBRATION, SUS_BEARING_NOISE_TURN, SUS_TIRE_CUPPING,),
        )

    @Rule(
        Symptom(name=SUS_TURN_CLICK),
        Observation(name=SUS_CV_BOOT_TORN),
        Symptom(name=SUS_WHEEL_VIBRATION),
        salience=75,
    )
    def r098_sus_cv_joint_failure(self):
        """R098: Worn CV joint (medium)."""
        self.conclude(
            "R098",
            "SUS_CV_JOINT_FAILURE",
            75,
            (SUS_TURN_CLICK, SUS_CV_BOOT_TORN, SUS_WHEEL_VIBRATION,),
        )

    @Rule(
        Observation(name=SUS_SPRING_BROKEN),
        Symptom(name=SUS_SAGGING),
        Symptom(name=SUS_BODY_ROLL),
        Symptom(name=SUS_SQUEAK),
        salience=85,
    )
    def r099_sus_broken_spring(self):
        """R099: Broken coil spring (high)."""
        self.conclude(
            "R099",
            "SUS_BROKEN_SPRING",
            85,
            (SUS_SPRING_BROKEN, SUS_SAGGING, SUS_BODY_ROLL, SUS_SQUEAK,),
        )

    @Rule(
        Observation(name=SUS_PS_LEAK),
        Observation(name=SUS_PS_WHINE),
        Symptom(name=SUS_HARD_STEERING),
        Observation(name=SUS_PS_BELT_SLIP),
        salience=65,
    )
    def r100_sus_power_steering_fault(self):
        """R100: Power steering pump, belt or leak fault (medium)."""
        self.conclude(
            "R100",
            "SUS_POWER_STEERING_FAULT",
            65,
            (SUS_PS_LEAK, SUS_PS_WHINE, SUS_HARD_STEERING, SUS_PS_BELT_SLIP,),
        )
