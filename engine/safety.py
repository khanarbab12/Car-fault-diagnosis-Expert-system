"""Conservative safety warnings based directly on reported assertions.

These warnings are independent of diagnosis-rule matching: a dangerous symptom
must still be surfaced even when the knowledge base has no complete rule for it.
"""

from dataclasses import dataclass
from typing import Iterable, List


@dataclass(frozen=True)
class SafetyAlert:
    code: str
    title: str
    instruction: str
    triggers: frozenset


SAFETY_ALERTS = (
    SafetyAlert(
        "STOP_ENGINE_OIL_PRESSURE",
        "Oil-pressure warning",
        "Pull over safely and switch the engine off. Do not continue driving with an oil-pressure warning. Check the oil only when safely parked; arrange professional inspection or towing if the warning remains.",
        frozenset({"eng_oil_light", "eng_oil_pressure_low"}),
    ),
    SafetyAlert(
        "STOP_ENGINE_OVERHEATING",
        "Engine overheating",
        "Pull over as soon as it is safe and switch the engine off. Never open a hot radiator or coolant cap. Let the vehicle cool and arrange inspection; do not keep driving while it overheats.",
        frozenset({"coo_overheating", "coo_gauge_high", "coo_steam_hood"}),
    ),
    SafetyAlert(
        "BRAKE_SYSTEM_UNSAFE",
        "Possible brake-system failure",
        "Do not drive if the brake pedal sinks, braking is weak, fluid is leaking, or the brakes grind severely. Stop in a safe place and arrange a tow or qualified inspection.",
        frozenset({"brk_pedal_sinks", "brk_spongy_pedal", "brk_hard_pedal", "brk_long_stop", "brk_grind", "brk_wheel_leak", "brk_master_leak", "brk_fluid_low"}),
    ),
    SafetyAlert(
        "FUEL_LEAK_OR_FUMES",
        "Possible fuel leak or fuel vapour in cabin",
        "Stop safely, switch the engine off, and move away from the vehicle. Avoid smoking, flames, and electrical sparks. Do not restart it; arrange recovery and inspection.",
        frozenset({"fue_smell_cabin", "fue_line_leak"}),
    ),
    SafetyAlert(
        "EXHAUST_IN_CABIN",
        "Exhaust entering the cabin",
        "Stop safely, switch the engine off, and get everyone into fresh air. Exhaust leaks can expose occupants to carbon monoxide. Do not continue the journey; arrange towing and inspection.",
        frozenset({"exh_fumes_cabin"}),
    ),
    SafetyAlert(
        "ELECTRICAL_OR_BATTERY_HEAT",
        "Electrical or battery overheating risk",
        "Park safely, switch the ignition off, and keep clear of a hot, swollen, smoking, or burning battery/wiring. Do not touch damaged battery components. Arrange professional recovery/inspection; call local emergency services if there is smoke or fire.",
        frozenset({"bat_burning_smell", "bat_swollen", "bat_cables_hot", "ele_plastic_smell"}),
    ),
    SafetyAlert(
        "WHEEL_OR_STEERING_INTEGRITY",
        "Possible wheel, steering, or suspension failure",
        "Do not drive with a wobbling wheel, broken spring, or confirmed play in a ball joint or tie-rod end. Have the vehicle recovered and inspected before use.",
        frozenset({"sus_wheel_wobble", "sus_spring_broken", "sus_ball_joint_play", "sus_tie_rod_play"}),
    ),
    SafetyAlert(
        "CATALYST_EXTREME_HEAT",
        "Catalytic converter is glowing hot",
        "Stop the vehicle safely, switch the engine off, and keep it away from dry grass or other combustible material. Do not touch the exhaust. Arrange towing/inspection; call emergency services if a fire starts.",
        frozenset({"exh_glowing"}),
    ),
)


def get_safety_alerts(assertions: Iterable[str]) -> List[SafetyAlert]:
    """Return each applicable warning once, in a stable safety-first order."""
    if assertions is None:
        return []
    if isinstance(assertions, (str, bytes)):
        raise TypeError("assertions must be an iterable of assertion names, not a string")
    selected = {value.strip().lower() for value in assertions if isinstance(value, str) and value.strip()}
    return [alert for alert in SAFETY_ALERTS if selected.intersection(alert.triggers)]
