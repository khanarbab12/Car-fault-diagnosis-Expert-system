"""Knowledge base: all 300 assertions (symptoms and observations) of the car fault expert system.

Every assertion is a string constant. A *symptom* is something the driver notices; an
*observation* is something found by inspection, measurement or a scan tool. The
``ASSERTIONS`` dictionary groups the constants by the 10 car subsystems (30 per subsystem).
"""

# ----------------------------------------------------------------------
# Engine (A001 - A030)
# ----------------------------------------------------------------------
ENG_CRANKS_NO_START     = "eng_cranks_no_start"
ENG_ROUGH_IDLE          = "eng_rough_idle"
ENG_STALLS_IDLE         = "eng_stalls_idle"
ENG_MISFIRE             = "eng_misfire"
ENG_CHECK_LIGHT         = "eng_check_light"
ENG_BLUE_SMOKE          = "eng_blue_smoke"
ENG_BLUE_SMOKE_STARTUP  = "eng_blue_smoke_startup"
ENG_WHITE_SMOKE         = "eng_white_smoke"
ENG_BLACK_SMOKE         = "eng_black_smoke"
ENG_OIL_CONSUMPTION     = "eng_oil_consumption"
ENG_KNOCKING            = "eng_knocking"
ENG_TICKING             = "eng_ticking"
ENG_OIL_LIGHT           = "eng_oil_light"
ENG_LOW_POWER           = "eng_low_power"
ENG_RATTLE_COLD_START   = "eng_rattle_cold_start"
ENG_HIGH_FUEL_USE       = "eng_high_fuel_use"
ENG_HESITATION          = "eng_hesitation"
ENG_OIL_MILKY           = "eng_oil_milky"
ENG_OIL_LEVEL_LOW       = "eng_oil_level_low"
ENG_COMPRESSION_LOW_ONE = "eng_compression_low_one"
ENG_COMPRESSION_LOW_ALL = "eng_compression_low_all"
ENG_ADJACENT_CYL_LOW    = "eng_adjacent_cyl_low"
ENG_PLUG_OILY           = "eng_plug_oily"
ENG_OIL_LEAK_VISIBLE    = "eng_oil_leak_visible"
ENG_VACUUM_LOW          = "eng_vacuum_low"
ENG_CAM_CODE            = "eng_cam_code"
ENG_MISFIRE_CODE        = "eng_misfire_code"
ENG_OIL_SLUDGE          = "eng_oil_sludge"
ENG_OIL_OVERDUE         = "eng_oil_overdue"
ENG_OIL_PRESSURE_LOW    = "eng_oil_pressure_low"

# ----------------------------------------------------------------------
# Battery & Charging (A031 - A060)
# ----------------------------------------------------------------------
BAT_SLOW_CRANK           = "bat_slow_crank"
BAT_CLICKING_NO_CRANK    = "bat_clicking_no_crank"
BAT_NO_DASH_LIGHTS       = "bat_no_dash_lights"
BAT_DIM_HEADLIGHTS       = "bat_dim_headlights"
BAT_BATTERY_LIGHT        = "bat_battery_light"
BAT_NEEDS_JUMP           = "bat_needs_jump"
BAT_DIES_OVERNIGHT       = "bat_dies_overnight"
BAT_DIES_DRIVING         = "bat_dies_driving"
BAT_ALT_WHINE            = "bat_alt_whine"
BAT_BURNING_SMELL        = "bat_burning_smell"
BAT_ELECTRICAL_FLICKER   = "bat_electrical_flicker"
BAT_WINDOWS_SLOW         = "bat_windows_slow"
BAT_RADIO_RESETS         = "bat_radio_resets"
BAT_VOLTAGE_LOW_OFF      = "bat_voltage_low_off"
BAT_VOLTAGE_LOW_RUNNING  = "bat_voltage_low_running"
BAT_VOLTAGE_HIGH_RUNNING = "bat_voltage_high_running"
BAT_TERMINAL_CORROSION   = "bat_terminal_corrosion"
BAT_LOOSE_TERMINAL       = "bat_loose_terminal"
BAT_OLD                  = "bat_old"
BAT_SWOLLEN              = "bat_swollen"
BAT_LOAD_TEST_FAIL       = "bat_load_test_fail"
BAT_PARASITIC_DRAIN      = "bat_parasitic_drain"
BAT_BELT_LOOSE           = "bat_belt_loose"
BAT_GROUND_CORRODED      = "bat_ground_corroded"
BAT_HOT_CLIMATE          = "bat_hot_climate"
BAT_ELECTROLYTE_LOW      = "bat_electrolyte_low"
BAT_CABLES_HOT           = "bat_cables_hot"
BAT_SHORT_TRIPS          = "bat_short_trips"
BAT_AFTER_JUMP_OK        = "bat_after_jump_ok"
BAT_ALT_OUTPUT_ZERO      = "bat_alt_output_zero"

# ----------------------------------------------------------------------
# Fuel System (A061 - A090)
# ----------------------------------------------------------------------
FUE_HARD_START          = "fue_hard_start"
FUE_LONG_CRANK          = "fue_long_crank"
FUE_STALLS_ACCEL        = "fue_stalls_accel"
FUE_HESITATION_ACCEL    = "fue_hesitation_accel"
FUE_POWER_LOSS_HILL     = "fue_power_loss_hill"
FUE_SPUTTER_HIGHWAY     = "fue_sputter_highway"
FUE_SMELL_OUTSIDE       = "fue_smell_outside"
FUE_SMELL_CABIN         = "fue_smell_cabin"
FUE_TANK_WHINE          = "fue_tank_whine"
FUE_POOR_MPG            = "fue_poor_mpg"
FUE_HOT_RESTART         = "fue_hot_restart"
FUE_SURGING_CRUISE      = "fue_surging_cruise"
FUE_DIES_CORNERING      = "fue_dies_cornering"
FUE_PRESSURE_LOW        = "fue_pressure_low"
FUE_PRESSURE_DROPS      = "fue_pressure_drops"
FUE_FILTER_OLD          = "fue_filter_old"
FUE_FLOW_LOW            = "fue_flow_low"
FUE_INJECTOR_LEAK       = "fue_injector_leak"
FUE_NO_INJECTOR_PULSE   = "fue_no_injector_pulse"
FUE_INJECTOR_SPRAY_POOR = "fue_injector_spray_poor"
FUE_NO_PUMP_PRIME       = "fue_no_pump_prime"
FUE_WATER_IN_FUEL       = "fue_water_in_fuel"
FUE_LEAN_CODE           = "fue_lean_code"
FUE_RICH_CODE           = "fue_rich_code"
FUE_EVAP_CODE           = "fue_evap_code"
FUE_CAP_LOOSE           = "fue_cap_loose"
FUE_FUEL_IN_VACUUM      = "fue_fuel_in_vacuum"
FUE_LINE_LEAK           = "fue_line_leak"
FUE_TANK_DEBRIS         = "fue_tank_debris"
FUE_TRIM_HIGH           = "fue_trim_high"

# ----------------------------------------------------------------------
# Ignition System (A091 - A120)
# ----------------------------------------------------------------------
IGN_MISFIRE_ACCEL       = "ign_misfire_accel"
IGN_MISFIRE_WET         = "ign_misfire_wet"
IGN_HARD_START          = "ign_hard_start"
IGN_NO_START_NO_SPARK   = "ign_no_start_no_spark"
IGN_BACKFIRE            = "ign_backfire"
IGN_STALLS_HOT          = "ign_stalls_hot"
IGN_ROUGH_IDLE          = "ign_rough_idle"
IGN_POOR_ACCEL          = "ign_poor_accel"
IGN_FUEL_USE            = "ign_fuel_use"
IGN_FLASHING_LIGHT      = "ign_flashing_light"
IGN_SHAKES_IDLE         = "ign_shakes_idle"
IGN_PINGING             = "ign_pinging"
IGN_TACH_JUMPS          = "ign_tach_jumps"
IGN_SPARK_WEAK          = "ign_spark_weak"
IGN_NO_SPARK_ALL        = "ign_no_spark_all"
IGN_NO_SPARK_ONE        = "ign_no_spark_one"
IGN_PLUGS_WORN          = "ign_plugs_worn"
IGN_PLUGS_FOULED        = "ign_plugs_fouled"
IGN_PLUGS_OVERDUE       = "ign_plugs_overdue"
IGN_COIL_RESISTANCE     = "ign_coil_resistance"
IGN_WIRES_CRACKED       = "ign_wires_cracked"
IGN_CAP_CRACKED         = "ign_cap_cracked"
IGN_CRANK_CODE          = "ign_crank_code"
IGN_CAM_CODE            = "ign_cam_code"
IGN_COIL_CODE           = "ign_coil_code"
IGN_MISFIRE_CODE_SINGLE = "ign_misfire_code_single"
IGN_TIMING_OFF          = "ign_timing_off"
IGN_MODULE_HOT          = "ign_module_hot"
IGN_KNOCK_CODE          = "ign_knock_code"
IGN_PLUGS_MELTED        = "ign_plugs_melted"

# ----------------------------------------------------------------------
# Cooling System (A121 - A150)
# ----------------------------------------------------------------------
COO_OVERHEATING       = "coo_overheating"
COO_GAUGE_HIGH        = "coo_gauge_high"
COO_GAUGE_LOW         = "coo_gauge_low"
COO_STEAM_HOOD        = "coo_steam_hood"
COO_HEATER_COLD       = "coo_heater_cold"
COO_SWEET_SMELL       = "coo_sweet_smell"
COO_FAN_NOISY         = "coo_fan_noisy"
COO_OVERHEAT_IDLE     = "coo_overheat_idle"
COO_OVERHEAT_HIGHWAY  = "coo_overheat_highway"
COO_COOLANT_LOSS      = "coo_coolant_loss"
COO_WARNING_LIGHT     = "coo_warning_light"
COO_WHINE_FRONT       = "coo_whine_front"
COO_GAUGE_ERRATIC     = "coo_gauge_erratic"
COO_LEVEL_LOW         = "coo_level_low"
COO_PUDDLE            = "coo_puddle"
COO_HOSE_BAD          = "coo_hose_bad"
COO_RADIATOR_LEAK     = "coo_radiator_leak"
COO_CAP_WEAK          = "coo_cap_weak"
COO_THERMOSTAT_CLOSED = "coo_thermostat_closed"
COO_THERMOSTAT_OPEN   = "coo_thermostat_open"
COO_FAN_NOT_RUNNING   = "coo_fan_not_running"
COO_FAN_CLUTCH_FREE   = "coo_fan_clutch_free"
COO_PUMP_LEAK         = "coo_pump_leak"
COO_PUMP_PLAY         = "coo_pump_play"
COO_FINS_BLOCKED      = "coo_fins_blocked"
COO_COLD_SPOTS        = "coo_cold_spots"
COO_COMBUSTION_GAS    = "coo_combustion_gas"
COO_COOLANT_RUSTY     = "coo_coolant_rusty"
COO_BELT_SLIPPING     = "coo_belt_slipping"
COO_TEMP_SENSOR_CODE  = "coo_temp_sensor_code"

# ----------------------------------------------------------------------
# Brake System (A151 - A180)
# ----------------------------------------------------------------------
BRK_SPONGY_PEDAL      = "brk_spongy_pedal"
BRK_PEDAL_SINKS       = "brk_pedal_sinks"
BRK_HARD_PEDAL        = "brk_hard_pedal"
BRK_SQUEAL            = "brk_squeal"
BRK_GRIND             = "brk_grind"
BRK_PULL_SIDE         = "brk_pull_side"
BRK_WHEEL_SHAKE       = "brk_wheel_shake"
BRK_WARNING_LIGHT     = "brk_warning_light"
BRK_ABS_LIGHT         = "brk_abs_light"
BRK_PARKING_WEAK      = "brk_parking_weak"
BRK_DRAG              = "brk_drag"
BRK_PEDAL_PULSE       = "brk_pedal_pulse"
BRK_LONG_STOP         = "brk_long_stop"
BRK_PADS_THIN         = "brk_pads_thin"
BRK_ROTORS_SCORED     = "brk_rotors_scored"
BRK_ROTORS_WARPED     = "brk_rotors_warped"
BRK_FLUID_LOW         = "brk_fluid_low"
BRK_FLUID_OLD         = "brk_fluid_old"
BRK_WHEEL_LEAK        = "brk_wheel_leak"
BRK_MASTER_LEAK       = "brk_master_leak"
BRK_BOOSTER_NO_ASSIST = "brk_booster_no_assist"
BRK_AIR_IN_LINES      = "brk_air_in_lines"
BRK_CALIPER_STICKING  = "brk_caliper_sticking"
BRK_ONE_WHEEL_HOT     = "brk_one_wheel_hot"
BRK_HOSE_SWOLLEN      = "brk_hose_swollen"
BRK_WHEEL_SENSOR_CODE = "brk_wheel_sensor_code"
BRK_ABS_PUMP_CODE     = "brk_abs_pump_code"
BRK_DRUM_WORN         = "brk_drum_worn"
BRK_CABLE_SEIZED      = "brk_cable_seized"
BRK_PADS_UNEVEN       = "brk_pads_uneven"

# ----------------------------------------------------------------------
# Transmission & Clutch (A181 - A210)
# ----------------------------------------------------------------------
TRN_SLIPPING          = "trn_slipping"
TRN_DELAYED_ENGAGE    = "trn_delayed_engage"
TRN_HARSH_SHIFT       = "trn_harsh_shift"
TRN_NO_REVERSE        = "trn_no_reverse"
TRN_LIMP_MODE         = "trn_limp_mode"
TRN_SHUDDER           = "trn_shudder"
TRN_WHINE_GEAR        = "trn_whine_gear"
TRN_CLUNK_ENGAGE      = "trn_clunk_engage"
TRN_BURNING_SMELL     = "trn_burning_smell"
TRN_GRINDING_SHIFT    = "trn_grinding_shift"
TRN_CLUTCH_SLIP       = "trn_clutch_slip"
TRN_POPS_OUT          = "trn_pops_out"
TRN_CLUTCH_STIFF      = "trn_clutch_stiff"
TRN_FLUID_LOW         = "trn_fluid_low"
TRN_FLUID_BURNT       = "trn_fluid_burnt"
TRN_FLUID_METAL       = "trn_fluid_metal"
TRN_FLUID_LEAK        = "trn_fluid_leak"
TRN_PAN_GASKET        = "trn_pan_gasket"
TRN_FILTER_OLD        = "trn_filter_old"
TRN_SOLENOID_CODE     = "trn_solenoid_code"
TRN_TCC_CODE          = "trn_tcc_code"
TRN_SPEED_SENSOR_CODE = "trn_speed_sensor_code"
TRN_LINE_PRESSURE_LOW = "trn_line_pressure_low"
TRN_DISC_THIN         = "trn_disc_thin"
TRN_FLYWHEEL_SPOTS    = "trn_flywheel_spots"
TRN_RELEASE_NOISE     = "trn_release_noise"
TRN_CLUTCH_HYD_LEAK   = "trn_clutch_hyd_leak"
TRN_LINKAGE_WORN      = "trn_linkage_worn"
TRN_MOUNT_WORN        = "trn_mount_worn"
TRN_RATIO_CODE        = "trn_ratio_code"

# ----------------------------------------------------------------------
# Electrical System (A211 - A240)
# ----------------------------------------------------------------------
ELE_STARTER_GRIND        = "ele_starter_grind"
ELE_STARTER_FREE_SPIN    = "ele_starter_free_spin"
ELE_HEADLIGHT_OUT        = "ele_headlight_out"
ELE_BLOWER_DEAD          = "ele_blower_dead"
ELE_WIPERS_SLOW          = "ele_wipers_slow"
ELE_WINDOWS_DEAD         = "ele_windows_dead"
ELE_HORN_DEAD            = "ele_horn_dead"
ELE_LOCKS_FAULT          = "ele_locks_fault"
ELE_FUSE_BLOWS           = "ele_fuse_blows"
ELE_CLUSTER_FLICKER      = "ele_cluster_flicker"
ELE_PLASTIC_SMELL        = "ele_plastic_smell"
ELE_AC_NO_ENGAGE         = "ele_ac_no_engage"
ELE_HYPERFLASH           = "ele_hyperflash"
ELE_STARTER_CURRENT_HIGH = "ele_starter_current_high"
ELE_SOLENOID_CLICK       = "ele_solenoid_click"
ELE_VOLT_DROP_STARTER    = "ele_volt_drop_starter"
ELE_FUSE_BLOWN_FOUND     = "ele_fuse_blown_found"
ELE_RELAY_STUCK          = "ele_relay_stuck"
ELE_GROUND_CORRODED      = "ele_ground_corroded"
ELE_WIRE_CHAFED          = "ele_wire_chafed"
ELE_CONNECTOR_CORRODED   = "ele_connector_corroded"
ELE_BULB_BURNT           = "ele_bulb_burnt"
ELE_SWITCH_FAIL          = "ele_switch_fail"
ELE_RESISTOR_OPEN        = "ele_resistor_open"
ELE_SHORT_TO_GROUND      = "ele_short_to_ground"
ELE_O2_CODE              = "ele_o2_code"
ELE_MAF_CODE             = "ele_maf_code"
ELE_TPS_CODE             = "ele_tps_code"
ELE_COMM_CODE            = "ele_comm_code"
ELE_RODENT_DAMAGE        = "ele_rodent_damage"

# ----------------------------------------------------------------------
# Exhaust & Emissions (A241 - A270)
# ----------------------------------------------------------------------
EXH_LOUD_RUMBLE       = "exh_loud_rumble"
EXH_RATTLE            = "exh_rattle"
EXH_ROTTEN_EGG        = "exh_rotten_egg"
EXH_FUMES_CABIN       = "exh_fumes_cabin"
EXH_TICKING_COLD      = "exh_ticking_cold"
EXH_POWER_LOSS        = "exh_power_loss"
EXH_GLOWING           = "exh_glowing"
EXH_HISSING           = "exh_hissing"
EXH_DRONE             = "exh_drone"
EXH_VIBRATION         = "exh_vibration"
EXH_WHITE_VAPOR       = "exh_white_vapor"
EXH_FAILED_EMISSIONS  = "exh_failed_emissions"
EXH_STALL_LOAD        = "exh_stall_load"
EXH_RUST_HOLE         = "exh_rust_hole"
EXH_CAT_CODE          = "exh_cat_code"
EXH_CAT_DISCOLORED    = "exh_cat_discolored"
EXH_BACKPRESSURE_HIGH = "exh_backpressure_high"
EXH_FLEX_CRACKED      = "exh_flex_cracked"
EXH_MANIFOLD_CRACK    = "exh_manifold_crack"
EXH_MANIFOLD_GASKET   = "exh_manifold_gasket"
EXH_HANGER_BROKEN     = "exh_hanger_broken"
EXH_MUFFLER_LOOSE     = "exh_muffler_loose"
EXH_O2_MIRROR         = "exh_o2_mirror"
EXH_EGR_CODE          = "exh_egr_code"
EXH_EGR_STUCK         = "exh_egr_stuck"
EXH_DPF_CODE          = "exh_dpf_code"
EXH_DPF_PRESSURE      = "exh_dpf_pressure"
EXH_SMOKE_TEST_LEAK   = "exh_smoke_test_leak"
EXH_CAT_RATTLE        = "exh_cat_rattle"
EXH_TAILPIPE_SOOTY    = "exh_tailpipe_sooty"

# ----------------------------------------------------------------------
# Suspension & Steering (A271 - A300)
# ----------------------------------------------------------------------
SUS_CLUNK_BUMPS        = "sus_clunk_bumps"
SUS_BOUNCY             = "sus_bouncy"
SUS_PULLS_SIDE         = "sus_pulls_side"
SUS_WANDER             = "sus_wander"
SUS_WHEEL_VIBRATION    = "sus_wheel_vibration"
SUS_UNEVEN_WEAR        = "sus_uneven_wear"
SUS_SQUEAK             = "sus_squeak"
SUS_NOSE_DIVE          = "sus_nose_dive"
SUS_BODY_ROLL          = "sus_body_roll"
SUS_SAGGING            = "sus_sagging"
SUS_STEERING_PLAY      = "sus_steering_play"
SUS_HARD_STEERING      = "sus_hard_steering"
SUS_TURN_CLICK         = "sus_turn_click"
SUS_STRUT_LEAK         = "sus_strut_leak"
SUS_BOUNCE_FAIL        = "sus_bounce_fail"
SUS_BALL_JOINT_PLAY    = "sus_ball_joint_play"
SUS_TIE_ROD_PLAY       = "sus_tie_rod_play"
SUS_BUSHING_CRACKED    = "sus_bushing_cracked"
SUS_SWAY_LINK_LOOSE    = "sus_sway_link_loose"
SUS_SPRING_BROKEN      = "sus_spring_broken"
SUS_BEARING_PLAY       = "sus_bearing_play"
SUS_ALIGNMENT_OUT      = "sus_alignment_out"
SUS_TIRE_CUPPING       = "sus_tire_cupping"
SUS_BEARING_NOISE_TURN = "sus_bearing_noise_turn"
SUS_CV_BOOT_TORN       = "sus_cv_boot_torn"
SUS_PS_LEAK            = "sus_ps_leak"
SUS_PS_WHINE           = "sus_ps_whine"
SUS_MOUNT_WORN         = "sus_mount_worn"
SUS_PS_BELT_SLIP       = "sus_ps_belt_slip"
SUS_WHEEL_WOBBLE       = "sus_wheel_wobble"

CATEGORY_LABELS = {
    "engine": "Engine",
    "battery": "Battery & Charging",
    "fuel_system": "Fuel System",
    "ignition": "Ignition System",
    "cooling": "Cooling System",
    "brake": "Brake System",
    "transmission": "Transmission & Clutch",
    "electrical": "Electrical System",
    "exhaust": "Exhaust & Emissions",
    "suspension": "Suspension & Steering",
}

# Assertions grouped by subsystem, in the order the interface asks about them.
ASSERTIONS = {
    "engine": [
        ENG_CRANKS_NO_START,
        ENG_ROUGH_IDLE,
        ENG_STALLS_IDLE,
        ENG_MISFIRE,
        ENG_CHECK_LIGHT,
        ENG_BLUE_SMOKE,
        ENG_BLUE_SMOKE_STARTUP,
        ENG_WHITE_SMOKE,
        ENG_BLACK_SMOKE,
        ENG_OIL_CONSUMPTION,
        ENG_KNOCKING,
        ENG_TICKING,
        ENG_OIL_LIGHT,
        ENG_LOW_POWER,
        ENG_RATTLE_COLD_START,
        ENG_HIGH_FUEL_USE,
        ENG_HESITATION,
        ENG_OIL_MILKY,
        ENG_OIL_LEVEL_LOW,
        ENG_COMPRESSION_LOW_ONE,
        ENG_COMPRESSION_LOW_ALL,
        ENG_ADJACENT_CYL_LOW,
        ENG_PLUG_OILY,
        ENG_OIL_LEAK_VISIBLE,
        ENG_VACUUM_LOW,
        ENG_CAM_CODE,
        ENG_MISFIRE_CODE,
        ENG_OIL_SLUDGE,
        ENG_OIL_OVERDUE,
        ENG_OIL_PRESSURE_LOW,
    ],
    "battery": [
        BAT_SLOW_CRANK,
        BAT_CLICKING_NO_CRANK,
        BAT_NO_DASH_LIGHTS,
        BAT_DIM_HEADLIGHTS,
        BAT_BATTERY_LIGHT,
        BAT_NEEDS_JUMP,
        BAT_DIES_OVERNIGHT,
        BAT_DIES_DRIVING,
        BAT_ALT_WHINE,
        BAT_BURNING_SMELL,
        BAT_ELECTRICAL_FLICKER,
        BAT_WINDOWS_SLOW,
        BAT_RADIO_RESETS,
        BAT_VOLTAGE_LOW_OFF,
        BAT_VOLTAGE_LOW_RUNNING,
        BAT_VOLTAGE_HIGH_RUNNING,
        BAT_TERMINAL_CORROSION,
        BAT_LOOSE_TERMINAL,
        BAT_OLD,
        BAT_SWOLLEN,
        BAT_LOAD_TEST_FAIL,
        BAT_PARASITIC_DRAIN,
        BAT_BELT_LOOSE,
        BAT_GROUND_CORRODED,
        BAT_HOT_CLIMATE,
        BAT_ELECTROLYTE_LOW,
        BAT_CABLES_HOT,
        BAT_SHORT_TRIPS,
        BAT_AFTER_JUMP_OK,
        BAT_ALT_OUTPUT_ZERO,
    ],
    "fuel_system": [
        FUE_HARD_START,
        FUE_LONG_CRANK,
        FUE_STALLS_ACCEL,
        FUE_HESITATION_ACCEL,
        FUE_POWER_LOSS_HILL,
        FUE_SPUTTER_HIGHWAY,
        FUE_SMELL_OUTSIDE,
        FUE_SMELL_CABIN,
        FUE_TANK_WHINE,
        FUE_POOR_MPG,
        FUE_HOT_RESTART,
        FUE_SURGING_CRUISE,
        FUE_DIES_CORNERING,
        FUE_PRESSURE_LOW,
        FUE_PRESSURE_DROPS,
        FUE_FILTER_OLD,
        FUE_FLOW_LOW,
        FUE_INJECTOR_LEAK,
        FUE_NO_INJECTOR_PULSE,
        FUE_INJECTOR_SPRAY_POOR,
        FUE_NO_PUMP_PRIME,
        FUE_WATER_IN_FUEL,
        FUE_LEAN_CODE,
        FUE_RICH_CODE,
        FUE_EVAP_CODE,
        FUE_CAP_LOOSE,
        FUE_FUEL_IN_VACUUM,
        FUE_LINE_LEAK,
        FUE_TANK_DEBRIS,
        FUE_TRIM_HIGH,
    ],
    "ignition": [
        IGN_MISFIRE_ACCEL,
        IGN_MISFIRE_WET,
        IGN_HARD_START,
        IGN_NO_START_NO_SPARK,
        IGN_BACKFIRE,
        IGN_STALLS_HOT,
        IGN_ROUGH_IDLE,
        IGN_POOR_ACCEL,
        IGN_FUEL_USE,
        IGN_FLASHING_LIGHT,
        IGN_SHAKES_IDLE,
        IGN_PINGING,
        IGN_TACH_JUMPS,
        IGN_SPARK_WEAK,
        IGN_NO_SPARK_ALL,
        IGN_NO_SPARK_ONE,
        IGN_PLUGS_WORN,
        IGN_PLUGS_FOULED,
        IGN_PLUGS_OVERDUE,
        IGN_COIL_RESISTANCE,
        IGN_WIRES_CRACKED,
        IGN_CAP_CRACKED,
        IGN_CRANK_CODE,
        IGN_CAM_CODE,
        IGN_COIL_CODE,
        IGN_MISFIRE_CODE_SINGLE,
        IGN_TIMING_OFF,
        IGN_MODULE_HOT,
        IGN_KNOCK_CODE,
        IGN_PLUGS_MELTED,
    ],
    "cooling": [
        COO_OVERHEATING,
        COO_GAUGE_HIGH,
        COO_GAUGE_LOW,
        COO_STEAM_HOOD,
        COO_HEATER_COLD,
        COO_SWEET_SMELL,
        COO_FAN_NOISY,
        COO_OVERHEAT_IDLE,
        COO_OVERHEAT_HIGHWAY,
        COO_COOLANT_LOSS,
        COO_WARNING_LIGHT,
        COO_WHINE_FRONT,
        COO_GAUGE_ERRATIC,
        COO_LEVEL_LOW,
        COO_PUDDLE,
        COO_HOSE_BAD,
        COO_RADIATOR_LEAK,
        COO_CAP_WEAK,
        COO_THERMOSTAT_CLOSED,
        COO_THERMOSTAT_OPEN,
        COO_FAN_NOT_RUNNING,
        COO_FAN_CLUTCH_FREE,
        COO_PUMP_LEAK,
        COO_PUMP_PLAY,
        COO_FINS_BLOCKED,
        COO_COLD_SPOTS,
        COO_COMBUSTION_GAS,
        COO_COOLANT_RUSTY,
        COO_BELT_SLIPPING,
        COO_TEMP_SENSOR_CODE,
    ],
    "brake": [
        BRK_SPONGY_PEDAL,
        BRK_PEDAL_SINKS,
        BRK_HARD_PEDAL,
        BRK_SQUEAL,
        BRK_GRIND,
        BRK_PULL_SIDE,
        BRK_WHEEL_SHAKE,
        BRK_WARNING_LIGHT,
        BRK_ABS_LIGHT,
        BRK_PARKING_WEAK,
        BRK_DRAG,
        BRK_PEDAL_PULSE,
        BRK_LONG_STOP,
        BRK_PADS_THIN,
        BRK_ROTORS_SCORED,
        BRK_ROTORS_WARPED,
        BRK_FLUID_LOW,
        BRK_FLUID_OLD,
        BRK_WHEEL_LEAK,
        BRK_MASTER_LEAK,
        BRK_BOOSTER_NO_ASSIST,
        BRK_AIR_IN_LINES,
        BRK_CALIPER_STICKING,
        BRK_ONE_WHEEL_HOT,
        BRK_HOSE_SWOLLEN,
        BRK_WHEEL_SENSOR_CODE,
        BRK_ABS_PUMP_CODE,
        BRK_DRUM_WORN,
        BRK_CABLE_SEIZED,
        BRK_PADS_UNEVEN,
    ],
    "transmission": [
        TRN_SLIPPING,
        TRN_DELAYED_ENGAGE,
        TRN_HARSH_SHIFT,
        TRN_NO_REVERSE,
        TRN_LIMP_MODE,
        TRN_SHUDDER,
        TRN_WHINE_GEAR,
        TRN_CLUNK_ENGAGE,
        TRN_BURNING_SMELL,
        TRN_GRINDING_SHIFT,
        TRN_CLUTCH_SLIP,
        TRN_POPS_OUT,
        TRN_CLUTCH_STIFF,
        TRN_FLUID_LOW,
        TRN_FLUID_BURNT,
        TRN_FLUID_METAL,
        TRN_FLUID_LEAK,
        TRN_PAN_GASKET,
        TRN_FILTER_OLD,
        TRN_SOLENOID_CODE,
        TRN_TCC_CODE,
        TRN_SPEED_SENSOR_CODE,
        TRN_LINE_PRESSURE_LOW,
        TRN_DISC_THIN,
        TRN_FLYWHEEL_SPOTS,
        TRN_RELEASE_NOISE,
        TRN_CLUTCH_HYD_LEAK,
        TRN_LINKAGE_WORN,
        TRN_MOUNT_WORN,
        TRN_RATIO_CODE,
    ],
    "electrical": [
        ELE_STARTER_GRIND,
        ELE_STARTER_FREE_SPIN,
        ELE_HEADLIGHT_OUT,
        ELE_BLOWER_DEAD,
        ELE_WIPERS_SLOW,
        ELE_WINDOWS_DEAD,
        ELE_HORN_DEAD,
        ELE_LOCKS_FAULT,
        ELE_FUSE_BLOWS,
        ELE_CLUSTER_FLICKER,
        ELE_PLASTIC_SMELL,
        ELE_AC_NO_ENGAGE,
        ELE_HYPERFLASH,
        ELE_STARTER_CURRENT_HIGH,
        ELE_SOLENOID_CLICK,
        ELE_VOLT_DROP_STARTER,
        ELE_FUSE_BLOWN_FOUND,
        ELE_RELAY_STUCK,
        ELE_GROUND_CORRODED,
        ELE_WIRE_CHAFED,
        ELE_CONNECTOR_CORRODED,
        ELE_BULB_BURNT,
        ELE_SWITCH_FAIL,
        ELE_RESISTOR_OPEN,
        ELE_SHORT_TO_GROUND,
        ELE_O2_CODE,
        ELE_MAF_CODE,
        ELE_TPS_CODE,
        ELE_COMM_CODE,
        ELE_RODENT_DAMAGE,
    ],
    "exhaust": [
        EXH_LOUD_RUMBLE,
        EXH_RATTLE,
        EXH_ROTTEN_EGG,
        EXH_FUMES_CABIN,
        EXH_TICKING_COLD,
        EXH_POWER_LOSS,
        EXH_GLOWING,
        EXH_HISSING,
        EXH_DRONE,
        EXH_VIBRATION,
        EXH_WHITE_VAPOR,
        EXH_FAILED_EMISSIONS,
        EXH_STALL_LOAD,
        EXH_RUST_HOLE,
        EXH_CAT_CODE,
        EXH_CAT_DISCOLORED,
        EXH_BACKPRESSURE_HIGH,
        EXH_FLEX_CRACKED,
        EXH_MANIFOLD_CRACK,
        EXH_MANIFOLD_GASKET,
        EXH_HANGER_BROKEN,
        EXH_MUFFLER_LOOSE,
        EXH_O2_MIRROR,
        EXH_EGR_CODE,
        EXH_EGR_STUCK,
        EXH_DPF_CODE,
        EXH_DPF_PRESSURE,
        EXH_SMOKE_TEST_LEAK,
        EXH_CAT_RATTLE,
        EXH_TAILPIPE_SOOTY,
    ],
    "suspension": [
        SUS_CLUNK_BUMPS,
        SUS_BOUNCY,
        SUS_PULLS_SIDE,
        SUS_WANDER,
        SUS_WHEEL_VIBRATION,
        SUS_UNEVEN_WEAR,
        SUS_SQUEAK,
        SUS_NOSE_DIVE,
        SUS_BODY_ROLL,
        SUS_SAGGING,
        SUS_STEERING_PLAY,
        SUS_HARD_STEERING,
        SUS_TURN_CLICK,
        SUS_STRUT_LEAK,
        SUS_BOUNCE_FAIL,
        SUS_BALL_JOINT_PLAY,
        SUS_TIE_ROD_PLAY,
        SUS_BUSHING_CRACKED,
        SUS_SWAY_LINK_LOOSE,
        SUS_SPRING_BROKEN,
        SUS_BEARING_PLAY,
        SUS_ALIGNMENT_OUT,
        SUS_TIRE_CUPPING,
        SUS_BEARING_NOISE_TURN,
        SUS_CV_BOOT_TORN,
        SUS_PS_LEAK,
        SUS_PS_WHINE,
        SUS_MOUNT_WORN,
        SUS_PS_BELT_SLIP,
        SUS_WHEEL_WOBBLE,
    ],
}

# value -> (assertion id, category, kind, plain-language text)
ASSERTION_INFO = {
    ENG_CRANKS_NO_START: ("A001", "engine", "symptom", 'Engine cranks but does not start'),
    ENG_ROUGH_IDLE: ("A002", "engine", "symptom", 'Rough idle'),
    ENG_STALLS_IDLE: ("A003", "engine", "symptom", 'Stalls at idle'),
    ENG_MISFIRE: ("A004", "engine", "symptom", 'Misfire under load'),
    ENG_CHECK_LIGHT: ("A005", "engine", "symptom", 'Check engine light on'),
    ENG_BLUE_SMOKE: ("A006", "engine", "symptom", 'Blue smoke from exhaust'),
    ENG_BLUE_SMOKE_STARTUP: ("A007", "engine", "symptom", 'Blue smoke on start-up'),
    ENG_WHITE_SMOKE: ("A008", "engine", "symptom", 'Persistent white smoke'),
    ENG_BLACK_SMOKE: ("A009", "engine", "symptom", 'Black smoke from exhaust'),
    ENG_OIL_CONSUMPTION: ("A010", "engine", "symptom", 'High oil consumption'),
    ENG_KNOCKING: ("A011", "engine", "symptom", 'Deep knocking from engine'),
    ENG_TICKING: ("A012", "engine", "symptom", 'Ticking from top of engine'),
    ENG_OIL_LIGHT: ("A013", "engine", "symptom", 'Oil pressure warning light'),
    ENG_LOW_POWER: ("A014", "engine", "symptom", 'Loss of engine power'),
    ENG_RATTLE_COLD_START: ("A015", "engine", "symptom", 'Rattle on cold start'),
    ENG_HIGH_FUEL_USE: ("A016", "engine", "symptom", 'High fuel consumption'),
    ENG_HESITATION: ("A017", "engine", "symptom", 'Hesitation on acceleration'),
    ENG_OIL_MILKY: ("A018", "engine", "observation", 'Milky oil on dipstick'),
    ENG_OIL_LEVEL_LOW: ("A019", "engine", "observation", 'Oil level below minimum'),
    ENG_COMPRESSION_LOW_ONE: ("A020", "engine", "observation", 'Low compression in one cylinder'),
    ENG_COMPRESSION_LOW_ALL: ("A021", "engine", "observation", 'Low compression in all cylinders'),
    ENG_ADJACENT_CYL_LOW: ("A022", "engine", "observation", 'Two adjacent cylinders low'),
    ENG_PLUG_OILY: ("A023", "engine", "observation", 'Oil-fouled spark plugs'),
    ENG_OIL_LEAK_VISIBLE: ("A024", "engine", "observation", 'Oil leak visible'),
    ENG_VACUUM_LOW: ("A025", "engine", "observation", 'Low or unsteady vacuum'),
    ENG_CAM_CODE: ("A026", "engine", "observation", 'Cam/crank correlation code'),
    ENG_MISFIRE_CODE: ("A027", "engine", "observation", 'Cylinder misfire code'),
    ENG_OIL_SLUDGE: ("A028", "engine", "observation", 'Sludge under oil cap'),
    ENG_OIL_OVERDUE: ("A029", "engine", "observation", 'Oil change overdue'),
    ENG_OIL_PRESSURE_LOW: ("A030", "engine", "observation", 'Low oil pressure on gauge'),
    BAT_SLOW_CRANK: ("A031", "battery", "symptom", 'Slow cranking'),
    BAT_CLICKING_NO_CRANK: ("A032", "battery", "symptom", 'Clicking, no crank'),
    BAT_NO_DASH_LIGHTS: ("A033", "battery", "symptom", 'Dash lights dead'),
    BAT_DIM_HEADLIGHTS: ("A034", "battery", "symptom", 'Dim headlights'),
    BAT_BATTERY_LIGHT: ("A035", "battery", "symptom", 'Battery warning light'),
    BAT_NEEDS_JUMP: ("A036", "battery", "symptom", 'Needs jump start'),
    BAT_DIES_OVERNIGHT: ("A037", "battery", "symptom", 'Battery dies overnight'),
    BAT_DIES_DRIVING: ("A038", "battery", "symptom", 'Dies while driving'),
    BAT_ALT_WHINE: ("A039", "battery", "symptom", 'Alternator whine'),
    BAT_BURNING_SMELL: ("A040", "battery", "symptom", 'Rotten-egg or burning smell'),
    BAT_ELECTRICAL_FLICKER: ("A041", "battery", "symptom", 'Flickering electrics'),
    BAT_WINDOWS_SLOW: ("A042", "battery", "symptom", 'Slow power windows'),
    BAT_RADIO_RESETS: ("A043", "battery", "symptom", 'Radio or clock resets'),
    BAT_VOLTAGE_LOW_OFF: ("A044", "battery", "observation", 'Under 12.0 V engine off'),
    BAT_VOLTAGE_LOW_RUNNING: ("A045", "battery", "observation", 'Under 13.5 V running'),
    BAT_VOLTAGE_HIGH_RUNNING: ("A046", "battery", "observation", 'Over 15.0 V running'),
    BAT_TERMINAL_CORROSION: ("A047", "battery", "observation", 'Corroded terminals'),
    BAT_LOOSE_TERMINAL: ("A048", "battery", "observation", 'Loose terminal clamp'),
    BAT_OLD: ("A049", "battery", "observation", 'Battery over 4 years old'),
    BAT_SWOLLEN: ("A050", "battery", "observation", 'Swollen battery case'),
    BAT_LOAD_TEST_FAIL: ("A051", "battery", "observation", 'Fails load test'),
    BAT_PARASITIC_DRAIN: ("A052", "battery", "observation", 'Parasitic drain'),
    BAT_BELT_LOOSE: ("A053", "battery", "observation", 'Loose or glazed alternator belt'),
    BAT_GROUND_CORRODED: ("A054", "battery", "observation", 'Corroded ground strap'),
    BAT_HOT_CLIMATE: ("A055", "battery", "observation", 'Hot climate use'),
    BAT_ELECTROLYTE_LOW: ("A056", "battery", "observation", 'Low electrolyte'),
    BAT_CABLES_HOT: ("A057", "battery", "observation", 'Hot starter cables'),
    BAT_SHORT_TRIPS: ("A058", "battery", "observation", 'Mostly short trips'),
    BAT_AFTER_JUMP_OK: ("A059", "battery", "observation", 'Runs fine after a jump'),
    BAT_ALT_OUTPUT_ZERO: ("A060", "battery", "observation", 'No alternator output'),
    FUE_HARD_START: ("A061", "fuel_system", "symptom", 'Hard starting'),
    FUE_LONG_CRANK: ("A062", "fuel_system", "symptom", 'Long cranking before start'),
    FUE_STALLS_ACCEL: ("A063", "fuel_system", "symptom", 'Stalls on acceleration'),
    FUE_HESITATION_ACCEL: ("A064", "fuel_system", "symptom", 'Hesitation under acceleration'),
    FUE_POWER_LOSS_HILL: ("A065", "fuel_system", "symptom", 'Power loss on hills'),
    FUE_SPUTTER_HIGHWAY: ("A066", "fuel_system", "symptom", 'Sputtering at highway speed'),
    FUE_SMELL_OUTSIDE: ("A067", "fuel_system", "symptom", 'Fuel smell outside'),
    FUE_SMELL_CABIN: ("A068", "fuel_system", "symptom", 'Fuel smell in cabin'),
    FUE_TANK_WHINE: ("A069", "fuel_system", "symptom", 'Whine from fuel tank'),
    FUE_POOR_MPG: ("A070", "fuel_system", "symptom", 'Poor fuel economy'),
    FUE_HOT_RESTART: ("A071", "fuel_system", "symptom", 'Hard to restart when hot'),
    FUE_SURGING_CRUISE: ("A072", "fuel_system", "symptom", 'Surging at steady speed'),
    FUE_DIES_CORNERING: ("A073", "fuel_system", "symptom", 'Dies when cornering or low tank'),
    FUE_PRESSURE_LOW: ("A074", "fuel_system", "observation", 'Low fuel pressure'),
    FUE_PRESSURE_DROPS: ("A075", "fuel_system", "observation", 'Pressure drops after shut-off'),
    FUE_FILTER_OLD: ("A076", "fuel_system", "observation", 'Fuel filter overdue'),
    FUE_FLOW_LOW: ("A077", "fuel_system", "observation", 'Low fuel flow'),
    FUE_INJECTOR_LEAK: ("A078", "fuel_system", "observation", 'Leaking injector'),
    FUE_NO_INJECTOR_PULSE: ("A079", "fuel_system", "observation", 'No injector pulse'),
    FUE_INJECTOR_SPRAY_POOR: ("A080", "fuel_system", "observation", 'Poor spray pattern'),
    FUE_NO_PUMP_PRIME: ("A081", "fuel_system", "observation", 'No pump prime sound'),
    FUE_WATER_IN_FUEL: ("A082", "fuel_system", "observation", 'Water in fuel'),
    FUE_LEAN_CODE: ("A083", "fuel_system", "observation", 'Lean code stored'),
    FUE_RICH_CODE: ("A084", "fuel_system", "observation", 'Rich code stored'),
    FUE_EVAP_CODE: ("A085", "fuel_system", "observation", 'EVAP code stored'),
    FUE_CAP_LOOSE: ("A086", "fuel_system", "observation", 'Loose or damaged fuel cap'),
    FUE_FUEL_IN_VACUUM: ("A087", "fuel_system", "observation", 'Fuel in vacuum line'),
    FUE_LINE_LEAK: ("A088", "fuel_system", "observation", 'Wet fuel line'),
    FUE_TANK_DEBRIS: ("A089", "fuel_system", "observation", 'Debris in tank'),
    FUE_TRIM_HIGH: ("A090", "fuel_system", "observation", 'High fuel trim'),
    IGN_MISFIRE_ACCEL: ("A091", "ignition", "symptom", 'Misfire when accelerating'),
    IGN_MISFIRE_WET: ("A092", "ignition", "symptom", 'Misfire in wet weather'),
    IGN_HARD_START: ("A093", "ignition", "symptom", 'Hard starting'),
    IGN_NO_START_NO_SPARK: ("A094", "ignition", "symptom", 'Cranks but never fires'),
    IGN_BACKFIRE: ("A095", "ignition", "symptom", 'Backfire through intake'),
    IGN_STALLS_HOT: ("A096", "ignition", "symptom", 'Stalls when hot'),
    IGN_ROUGH_IDLE: ("A097", "ignition", "symptom", 'Rough idle'),
    IGN_POOR_ACCEL: ("A098", "ignition", "symptom", 'Poor acceleration'),
    IGN_FUEL_USE: ("A099", "ignition", "symptom", 'Higher fuel use'),
    IGN_FLASHING_LIGHT: ("A100", "ignition", "symptom", 'Flashing check engine light'),
    IGN_SHAKES_IDLE: ("A101", "ignition", "symptom", 'Shaking at idle'),
    IGN_PINGING: ("A102", "ignition", "symptom", 'Pinging under load'),
    IGN_TACH_JUMPS: ("A103", "ignition", "symptom", 'Tachometer jumps'),
    IGN_SPARK_WEAK: ("A104", "ignition", "observation", 'Weak spark'),
    IGN_NO_SPARK_ALL: ("A105", "ignition", "observation", 'No spark on all cylinders'),
    IGN_NO_SPARK_ONE: ("A106", "ignition", "observation", 'No spark on one cylinder'),
    IGN_PLUGS_WORN: ("A107", "ignition", "observation", 'Worn spark plugs'),
    IGN_PLUGS_FOULED: ("A108", "ignition", "observation", 'Carbon-fouled plugs'),
    IGN_PLUGS_OVERDUE: ("A109", "ignition", "observation", 'Plugs overdue'),
    IGN_COIL_RESISTANCE: ("A110", "ignition", "observation", 'Coil resistance out of spec'),
    IGN_WIRES_CRACKED: ("A111", "ignition", "observation", 'Cracked plug wires'),
    IGN_CAP_CRACKED: ("A112", "ignition", "observation", 'Cracked distributor cap'),
    IGN_CRANK_CODE: ("A113", "ignition", "observation", 'Crank sensor code'),
    IGN_CAM_CODE: ("A114", "ignition", "observation", 'Cam sensor code'),
    IGN_COIL_CODE: ("A115", "ignition", "observation", 'Ignition coil code'),
    IGN_MISFIRE_CODE_SINGLE: ("A116", "ignition", "observation", 'Single-cylinder misfire code'),
    IGN_TIMING_OFF: ("A117", "ignition", "observation", 'Ignition timing incorrect'),
    IGN_MODULE_HOT: ("A118", "ignition", "observation", 'Module fails when hot'),
    IGN_KNOCK_CODE: ("A119", "ignition", "observation", 'Knock sensor code'),
    IGN_PLUGS_MELTED: ("A120", "ignition", "observation", 'Melted plug electrodes'),
    COO_OVERHEATING: ("A121", "cooling", "symptom", 'Engine overheating'),
    COO_GAUGE_HIGH: ("A122", "cooling", "symptom", 'Temperature gauge high'),
    COO_GAUGE_LOW: ("A123", "cooling", "symptom", 'Engine never warms up'),
    COO_STEAM_HOOD: ("A124", "cooling", "symptom", 'Steam from hood'),
    COO_HEATER_COLD: ("A125", "cooling", "symptom", 'Heater blows cold'),
    COO_SWEET_SMELL: ("A126", "cooling", "symptom", 'Sweet coolant smell'),
    COO_FAN_NOISY: ("A127", "cooling", "symptom", 'Loud cooling fan'),
    COO_OVERHEAT_IDLE: ("A128", "cooling", "symptom", 'Overheats only at idle'),
    COO_OVERHEAT_HIGHWAY: ("A129", "cooling", "symptom", 'Overheats at speed'),
    COO_COOLANT_LOSS: ("A130", "cooling", "symptom", 'Coolant loss, no visible leak'),
    COO_WARNING_LIGHT: ("A131", "cooling", "symptom", 'Coolant warning light'),
    COO_WHINE_FRONT: ("A132", "cooling", "symptom", 'Whine from engine front'),
    COO_GAUGE_ERRATIC: ("A133", "cooling", "symptom", 'Erratic temperature gauge'),
    COO_LEVEL_LOW: ("A134", "cooling", "observation", 'Coolant level low'),
    COO_PUDDLE: ("A135", "cooling", "observation", 'Coolant puddle under car'),
    COO_HOSE_BAD: ("A136", "cooling", "observation", 'Swollen or cracked hose'),
    COO_RADIATOR_LEAK: ("A137", "cooling", "observation", 'Radiator leak'),
    COO_CAP_WEAK: ("A138", "cooling", "observation", 'Radiator cap fails test'),
    COO_THERMOSTAT_CLOSED: ("A139", "cooling", "observation", 'Thermostat stuck closed'),
    COO_THERMOSTAT_OPEN: ("A140", "cooling", "observation", 'Thermostat stuck open'),
    COO_FAN_NOT_RUNNING: ("A141", "cooling", "observation", 'Electric fan not running'),
    COO_FAN_CLUTCH_FREE: ("A142", "cooling", "observation", 'Fan clutch spins freely'),
    COO_PUMP_LEAK: ("A143", "cooling", "observation", 'Water pump weep hole leak'),
    COO_PUMP_PLAY: ("A144", "cooling", "observation", 'Water pump shaft play'),
    COO_FINS_BLOCKED: ("A145", "cooling", "observation", 'Radiator fins blocked'),
    COO_COLD_SPOTS: ("A146", "cooling", "observation", 'Radiator cold spots'),
    COO_COMBUSTION_GAS: ("A147", "cooling", "observation", 'Exhaust gas in coolant'),
    COO_COOLANT_RUSTY: ("A148", "cooling", "observation", 'Rusty or sludgy coolant'),
    COO_BELT_SLIPPING: ("A149", "cooling", "observation", 'Slipping drive belt'),
    COO_TEMP_SENSOR_CODE: ("A150", "cooling", "observation", 'Coolant temp sensor code'),
    BRK_SPONGY_PEDAL: ("A151", "brake", "symptom", 'Spongy brake pedal'),
    BRK_PEDAL_SINKS: ("A152", "brake", "symptom", 'Pedal sinks to floor'),
    BRK_HARD_PEDAL: ("A153", "brake", "symptom", 'Hard brake pedal'),
    BRK_SQUEAL: ("A154", "brake", "symptom", 'Squealing when braking'),
    BRK_GRIND: ("A155", "brake", "symptom", 'Grinding when braking'),
    BRK_PULL_SIDE: ("A156", "brake", "symptom", 'Pulls to one side when braking'),
    BRK_WHEEL_SHAKE: ("A157", "brake", "symptom", 'Steering wheel shakes when braking'),
    BRK_WARNING_LIGHT: ("A158", "brake", "symptom", 'Brake warning light'),
    BRK_ABS_LIGHT: ("A159", "brake", "symptom", 'ABS warning light'),
    BRK_PARKING_WEAK: ("A160", "brake", "symptom", 'Weak parking brake'),
    BRK_DRAG: ("A161", "brake", "symptom", 'Brakes drag'),
    BRK_PEDAL_PULSE: ("A162", "brake", "symptom", 'Pulsating pedal'),
    BRK_LONG_STOP: ("A163", "brake", "symptom", 'Longer stopping distance'),
    BRK_PADS_THIN: ("A164", "brake", "observation", 'Pads below 3 mm'),
    BRK_ROTORS_SCORED: ("A165", "brake", "observation", 'Scored rotors'),
    BRK_ROTORS_WARPED: ("A166", "brake", "observation", 'Warped rotors'),
    BRK_FLUID_LOW: ("A167", "brake", "observation", 'Brake fluid low'),
    BRK_FLUID_OLD: ("A168", "brake", "observation", 'Old or dark fluid'),
    BRK_WHEEL_LEAK: ("A169", "brake", "observation", 'Fluid leak at wheel'),
    BRK_MASTER_LEAK: ("A170", "brake", "observation", 'Fluid leak at master cylinder'),
    BRK_BOOSTER_NO_ASSIST: ("A171", "brake", "observation", 'No booster assist'),
    BRK_AIR_IN_LINES: ("A172", "brake", "observation", 'Air in brake lines'),
    BRK_CALIPER_STICKING: ("A173", "brake", "observation", 'Sticking caliper'),
    BRK_ONE_WHEEL_HOT: ("A174", "brake", "observation", 'One wheel much hotter'),
    BRK_HOSE_SWOLLEN: ("A175", "brake", "observation", 'Swollen brake hose'),
    BRK_WHEEL_SENSOR_CODE: ("A176", "brake", "observation", 'Wheel speed sensor code'),
    BRK_ABS_PUMP_CODE: ("A177", "brake", "observation", 'ABS pump code'),
    BRK_DRUM_WORN: ("A178", "brake", "observation", 'Rear shoes worn'),
    BRK_CABLE_SEIZED: ("A179", "brake", "observation", 'Seized parking cable'),
    BRK_PADS_UNEVEN: ("A180", "brake", "observation", 'Uneven pad wear'),
    TRN_SLIPPING: ("A181", "transmission", "symptom", 'Gears slipping'),
    TRN_DELAYED_ENGAGE: ("A182", "transmission", "symptom", 'Delayed engagement'),
    TRN_HARSH_SHIFT: ("A183", "transmission", "symptom", 'Harsh shifts'),
    TRN_NO_REVERSE: ("A184", "transmission", "symptom", 'No reverse'),
    TRN_LIMP_MODE: ("A185", "transmission", "symptom", 'Stuck in limp mode'),
    TRN_SHUDDER: ("A186", "transmission", "symptom", 'Shudder at cruising speed'),
    TRN_WHINE_GEAR: ("A187", "transmission", "symptom", 'Whine in gear'),
    TRN_CLUNK_ENGAGE: ("A188", "transmission", "symptom", 'Clunk when engaging'),
    TRN_BURNING_SMELL: ("A189", "transmission", "symptom", 'Burning smell'),
    TRN_GRINDING_SHIFT: ("A190", "transmission", "symptom", 'Grinding when shifting'),
    TRN_CLUTCH_SLIP: ("A191", "transmission", "symptom", 'Clutch slipping'),
    TRN_POPS_OUT: ("A192", "transmission", "symptom", 'Pops out of gear'),
    TRN_CLUTCH_STIFF: ("A193", "transmission", "symptom", 'Stiff or noisy clutch pedal'),
    TRN_FLUID_LOW: ("A194", "transmission", "observation", 'Fluid level low'),
    TRN_FLUID_BURNT: ("A195", "transmission", "observation", 'Burnt fluid'),
    TRN_FLUID_METAL: ("A196", "transmission", "observation", 'Metal in fluid'),
    TRN_FLUID_LEAK: ("A197", "transmission", "observation", 'Visible fluid leak'),
    TRN_PAN_GASKET: ("A198", "transmission", "observation", 'Pan gasket leaking'),
    TRN_FILTER_OLD: ("A199", "transmission", "observation", 'Filter never changed'),
    TRN_SOLENOID_CODE: ("A200", "transmission", "observation", 'Shift solenoid code'),
    TRN_TCC_CODE: ("A201", "transmission", "observation", 'Torque converter clutch code'),
    TRN_SPEED_SENSOR_CODE: ("A202", "transmission", "observation", 'Speed sensor code'),
    TRN_LINE_PRESSURE_LOW: ("A203", "transmission", "observation", 'Low line pressure'),
    TRN_DISC_THIN: ("A204", "transmission", "observation", 'Clutch disc worn'),
    TRN_FLYWHEEL_SPOTS: ("A205", "transmission", "observation", 'Flywheel hot spots'),
    TRN_RELEASE_NOISE: ("A206", "transmission", "observation", 'Release bearing noise'),
    TRN_CLUTCH_HYD_LEAK: ("A207", "transmission", "observation", 'Clutch hydraulic leak'),
    TRN_LINKAGE_WORN: ("A208", "transmission", "observation", 'Worn shift linkage'),
    TRN_MOUNT_WORN: ("A209", "transmission", "observation", 'Broken transmission mount'),
    TRN_RATIO_CODE: ("A210", "transmission", "observation", 'Gear ratio code'),
    ELE_STARTER_GRIND: ("A211", "electrical", "symptom", 'Grinding when starting'),
    ELE_STARTER_FREE_SPIN: ("A212", "electrical", "symptom", 'Starter spins, engine does not turn'),
    ELE_HEADLIGHT_OUT: ("A213", "electrical", "symptom", 'Headlight not working'),
    ELE_BLOWER_DEAD: ("A214", "electrical", "symptom", 'Blower fan dead'),
    ELE_WIPERS_SLOW: ("A215", "electrical", "symptom", 'Slow or dead wipers'),
    ELE_WINDOWS_DEAD: ("A216", "electrical", "symptom", 'Power windows dead'),
    ELE_HORN_DEAD: ("A217", "electrical", "symptom", 'Horn not working'),
    ELE_LOCKS_FAULT: ("A218", "electrical", "symptom", 'Central locking fault'),
    ELE_FUSE_BLOWS: ("A219", "electrical", "symptom", 'Fuse keeps blowing'),
    ELE_CLUSTER_FLICKER: ("A220", "electrical", "symptom", 'Instrument cluster flicker'),
    ELE_PLASTIC_SMELL: ("A221", "electrical", "symptom", 'Burning plastic smell'),
    ELE_AC_NO_ENGAGE: ("A222", "electrical", "symptom", 'A/C clutch will not engage'),
    ELE_HYPERFLASH: ("A223", "electrical", "symptom", 'Turn signals flash fast'),
    ELE_STARTER_CURRENT_HIGH: ("A224", "electrical", "observation", 'Starter draws high current'),
    ELE_SOLENOID_CLICK: ("A225", "electrical", "observation", 'Solenoid clicks, motor silent'),
    ELE_VOLT_DROP_STARTER: ("A226", "electrical", "observation", 'Voltage drop in starter circuit'),
    ELE_FUSE_BLOWN_FOUND: ("A227", "electrical", "observation", 'Blown fuse found'),
    ELE_RELAY_STUCK: ("A228", "electrical", "observation", 'Relay does not click'),
    ELE_GROUND_CORRODED: ("A229", "electrical", "observation", 'Corroded ground point'),
    ELE_WIRE_CHAFED: ("A230", "electrical", "observation", 'Chafed wiring'),
    ELE_CONNECTOR_CORRODED: ("A231", "electrical", "observation", 'Corroded connector'),
    ELE_BULB_BURNT: ("A232", "electrical", "observation", 'Burnt-out bulb'),
    ELE_SWITCH_FAIL: ("A233", "electrical", "observation", 'Switch fails continuity'),
    ELE_RESISTOR_OPEN: ("A234", "electrical", "observation", 'Blower resistor open'),
    ELE_SHORT_TO_GROUND: ("A235", "electrical", "observation", 'Short to ground'),
    ELE_O2_CODE: ("A236", "electrical", "observation", 'Oxygen sensor code'),
    ELE_MAF_CODE: ("A237", "electrical", "observation", 'MAF sensor code'),
    ELE_TPS_CODE: ("A238", "electrical", "observation", 'Throttle position sensor code'),
    ELE_COMM_CODE: ("A239", "electrical", "observation", 'Lost communication code'),
    ELE_RODENT_DAMAGE: ("A240", "electrical", "observation", 'Rodent damage'),
    EXH_LOUD_RUMBLE: ("A241", "exhaust", "symptom", 'Loud exhaust rumble'),
    EXH_RATTLE: ("A242", "exhaust", "symptom", 'Rattle from underneath'),
    EXH_ROTTEN_EGG: ("A243", "exhaust", "symptom", 'Rotten-egg smell'),
    EXH_FUMES_CABIN: ("A244", "exhaust", "symptom", 'Exhaust smell in cabin'),
    EXH_TICKING_COLD: ("A245", "exhaust", "symptom", 'Ticking when cold'),
    EXH_POWER_LOSS: ("A246", "exhaust", "symptom", 'Gradual power loss'),
    EXH_GLOWING: ("A247", "exhaust", "symptom", 'Red-hot converter'),
    EXH_HISSING: ("A248", "exhaust", "symptom", 'Hissing from exhaust'),
    EXH_DRONE: ("A249", "exhaust", "symptom", 'Drone at cruising speed'),
    EXH_VIBRATION: ("A250", "exhaust", "symptom", 'Vibration in floor'),
    EXH_WHITE_VAPOR: ("A251", "exhaust", "symptom", 'Persistent water or vapour'),
    EXH_FAILED_EMISSIONS: ("A252", "exhaust", "symptom", 'Failed emissions test'),
    EXH_STALL_LOAD: ("A253", "exhaust", "symptom", 'Stalls under heavy load'),
    EXH_RUST_HOLE: ("A254", "exhaust", "observation", 'Holes in muffler or pipe'),
    EXH_CAT_CODE: ("A255", "exhaust", "observation", 'Catalyst efficiency code'),
    EXH_CAT_DISCOLORED: ("A256", "exhaust", "observation", 'Discoloured converter'),
    EXH_BACKPRESSURE_HIGH: ("A257", "exhaust", "observation", 'High back pressure'),
    EXH_FLEX_CRACKED: ("A258", "exhaust", "observation", 'Cracked flex pipe'),
    EXH_MANIFOLD_CRACK: ("A259", "exhaust", "observation", 'Cracked manifold'),
    EXH_MANIFOLD_GASKET: ("A260", "exhaust", "observation", 'Manifold gasket soot trail'),
    EXH_HANGER_BROKEN: ("A261", "exhaust", "observation", 'Broken hanger'),
    EXH_MUFFLER_LOOSE: ("A262", "exhaust", "observation", 'Loose muffler baffle'),
    EXH_O2_MIRROR: ("A263", "exhaust", "observation", 'Downstream O2 mirrors upstream'),
    EXH_EGR_CODE: ("A264", "exhaust", "observation", 'EGR flow code'),
    EXH_EGR_STUCK: ("A265", "exhaust", "observation", 'EGR valve stuck'),
    EXH_DPF_CODE: ("A266", "exhaust", "observation", 'DPF code'),
    EXH_DPF_PRESSURE: ("A267", "exhaust", "observation", 'High DPF differential pressure'),
    EXH_SMOKE_TEST_LEAK: ("A268", "exhaust", "observation", 'Leak found in smoke test'),
    EXH_CAT_RATTLE: ("A269", "exhaust", "observation", 'Converter rattles when tapped'),
    EXH_TAILPIPE_SOOTY: ("A270", "exhaust", "observation", 'Sooty tailpipe'),
    SUS_CLUNK_BUMPS: ("A271", "suspension", "symptom", 'Clunk over bumps'),
    SUS_BOUNCY: ("A272", "suspension", "symptom", 'Bouncy ride'),
    SUS_PULLS_SIDE: ("A273", "suspension", "symptom", 'Pulls to one side'),
    SUS_WANDER: ("A274", "suspension", "symptom", 'Steering wander'),
    SUS_WHEEL_VIBRATION: ("A275", "suspension", "symptom", 'Vibration through steering wheel'),
    SUS_UNEVEN_WEAR: ("A276", "suspension", "symptom", 'Uneven tyre wear'),
    SUS_SQUEAK: ("A277", "suspension", "symptom", 'Squeak over bumps'),
    SUS_NOSE_DIVE: ("A278", "suspension", "symptom", 'Nose dive when braking'),
    SUS_BODY_ROLL: ("A279", "suspension", "symptom", 'Excess body roll'),
    SUS_SAGGING: ("A280", "suspension", "symptom", 'Sagging corner'),
    SUS_STEERING_PLAY: ("A281", "suspension", "symptom", 'Loose steering'),
    SUS_HARD_STEERING: ("A282", "suspension", "symptom", 'Heavy steering'),
    SUS_TURN_CLICK: ("A283", "suspension", "symptom", 'Clicking when turning'),
    SUS_STRUT_LEAK: ("A284", "suspension", "observation", 'Oil leaking from shock'),
    SUS_BOUNCE_FAIL: ("A285", "suspension", "observation", 'Fails bounce test'),
    SUS_BALL_JOINT_PLAY: ("A286", "suspension", "observation", 'Ball joint play'),
    SUS_TIE_ROD_PLAY: ("A287", "suspension", "observation", 'Tie rod end play'),
    SUS_BUSHING_CRACKED: ("A288", "suspension", "observation", 'Cracked bushings'),
    SUS_SWAY_LINK_LOOSE: ("A289", "suspension", "observation", 'Loose sway bar link'),
    SUS_SPRING_BROKEN: ("A290", "suspension", "observation", 'Broken coil spring'),
    SUS_BEARING_PLAY: ("A291", "suspension", "observation", 'Wheel bearing play'),
    SUS_ALIGNMENT_OUT: ("A292", "suspension", "observation", 'Alignment out of spec'),
    SUS_TIRE_CUPPING: ("A293", "suspension", "observation", 'Cupped tyres'),
    SUS_BEARING_NOISE_TURN: ("A294", "suspension", "observation", 'Bearing noise changes in turns'),
    SUS_CV_BOOT_TORN: ("A295", "suspension", "observation", 'Torn CV boot'),
    SUS_PS_LEAK: ("A296", "suspension", "observation", 'Power steering fluid leak'),
    SUS_PS_WHINE: ("A297", "suspension", "observation", 'Power steering pump whine'),
    SUS_MOUNT_WORN: ("A298", "suspension", "observation", 'Worn strut mount'),
    SUS_PS_BELT_SLIP: ("A299", "suspension", "observation", 'Power steering belt slipping'),
    SUS_WHEEL_WOBBLE: ("A300", "suspension", "observation", 'Wheel wobbles when lifted'),
}

ALL_ASSERTIONS = [value for values in ASSERTIONS.values() for value in values]
ASSERTION_KIND = {value: info[2] for value, info in ASSERTION_INFO.items()}
ASSERTION_TEXT = {value: info[3] for value, info in ASSERTION_INFO.items()}
ASSERTION_ID = {value: info[0] for value, info in ASSERTION_INFO.items()}
ASSERTION_CATEGORY = {value: info[1] for value, info in ASSERTION_INFO.items()}

SYMPTOM = "symptom"
OBSERVATION = "observation"


def is_valid_assertion(value):
    """True if ``value`` is one of the 300 known assertions."""
    return value in ASSERTION_INFO
