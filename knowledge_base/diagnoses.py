"""Knowledge base: the 100 faults the system can diagnose, with severity and repair advice."""

NO_DIAGNOSIS = "NO_DIAGNOSIS"
SEVERITY_LEVELS = ("low", "medium", "high", "critical")

DIAGNOSES = {
    "ENG_HEAD_GASKET_FAILURE": {
        "name": 'Blown head gasket',
        "category": "engine",
        "severity": "critical",
        "advice": (
            'Stop driving. Coolant is entering the oil or cylinders. Pressure-test the '
            'cooling system, then replace the head gasket and check the head for warping.'
        ),
    },
    "ENG_PISTON_RING_WEAR": {
        "name": 'Worn piston rings',
        "category": "engine",
        "severity": "high",
        "advice": (
            'Oil is burning past the rings. Confirm with a leak-down test. Repair needs an '
            'engine rebuild or replacement; keep the oil topped up until then.'
        ),
    },
    "ENG_VALVE_SEAL_LEAK": {
        "name": 'Leaking valve stem seals',
        "category": "engine",
        "severity": "medium",
        "advice": (
            'Replace the valve stem seals. The engine is usable short term, but monitor oil '
            'level because the catalytic converter can be damaged by oil burning.'
        ),
    },
    "ENG_BEARING_FAILURE": {
        "name": 'Worn connecting rod or main bearings',
        "category": "engine",
        "severity": "critical",
        "advice": (
            'Switch the engine off now. Continued running will destroy the crankshaft. '
            'Inspect bearings and replace them, or replace the engine.'
        ),
    },
    "ENG_OIL_STARVATION": {
        "name": 'Engine running low on oil',
        "category": "engine",
        "severity": "critical",
        "advice": (
            'Stop and top up with the correct oil grade. Find and fix the leak before '
            'driving again, then check for bearing damage.'
        ),
    },
    "ENG_TIMING_CHAIN_STRETCH": {
        "name": 'Stretched timing chain or worn tensioner',
        "category": "engine",
        "severity": "high",
        "advice": (
            'Replace the timing chain, guides and tensioner as a set. A chain that skips a '
            'tooth can bend valves, so avoid hard driving.'
        ),
    },
    "ENG_LIFTER_NOISE": {
        "name": 'Noisy hydraulic lifters from dirty oil',
        "category": "engine",
        "severity": "low",
        "advice": (
            'Change the oil and filter now with a quality oil, and consider an engine '
            'flush. Re-check the noise after 500 km.'
        ),
    },
    "ENG_BURNT_VALVE": {
        "name": 'Burnt or leaking exhaust valve',
        "category": "engine",
        "severity": "high",
        "advice": (
            'Do a leak-down test to confirm. The cylinder head needs to come off for a '
            'valve job or valve replacement.'
        ),
    },
    "ENG_VACUUM_LEAK": {
        "name": 'Intake vacuum leak',
        "category": "engine",
        "severity": "medium",
        "advice": (
            'Check hoses, the intake manifold gasket and the brake booster line with a '
            'smoke machine or carb cleaner spray. Replace any cracked parts.'
        ),
    },
    "ENG_OIL_SLUDGE_BUILDUP": {
        "name": 'Oil sludge build-up',
        "category": "engine",
        "severity": "medium",
        "advice": (
            'Change the oil and filter, clean the oil strainer, and shorten future oil '
            'change intervals. Low oil pressure with sludge can starve the engine.'
        ),
    },
    "ENG_WORN_ENGINE": {
        "name": 'General engine wear (high mileage)',
        "category": "engine",
        "severity": "medium",
        "advice": (
            'Run a compression and leak-down test to see how worn it is. Decide between a '
            'rebuild, a replacement engine or accepting the wear with frequent oil checks.'
        ),
    },
    "ENG_TIMING_JUMPED": {
        "name": 'Timing belt or chain jumped a tooth',
        "category": "engine",
        "severity": "critical",
        "advice": (
            'Do not keep cranking. Remove the timing cover, check the timing marks and '
            'compression. Valve damage is possible.'
        ),
    },
    "ENG_OIL_LEAK_GASKET": {
        "name": 'Leaking valve cover or crank seal',
        "category": "engine",
        "severity": "low",
        "advice": (
            'Find the source with a clean engine and UV dye. Replace the valve cover gasket '
            'or the leaking seal, and keep the oil level topped up.'
        ),
    },
    "ENG_IDLE_CONTROL_FAULT": {
        "name": 'Idle control or throttle body fault',
        "category": "engine",
        "severity": "low",
        "advice": (
            'Clean the throttle body and idle air control valve, then perform the idle '
            'relearn procedure. Replace the valve if the problem remains.'
        ),
    },
    "ENG_RICH_MIXTURE": {
        "name": 'Engine running rich',
        "category": "engine",
        "severity": "medium",
        "advice": (
            'Check the air filter, MAF sensor, coolant temperature sensor and injectors. '
            'Fix the cause soon to protect the catalytic converter.'
        ),
    },
    "BAT_WEAK_OLD_BATTERY": {
        "name": 'Weak, aged battery',
        "category": "battery",
        "severity": "medium",
        "advice": (
            'Replace the battery with the correct size and rating. Test the alternator '
            'output after fitting.'
        ),
    },
    "BAT_TERMINAL_CORROSION": {
        "name": 'Corroded battery terminals',
        "category": "battery",
        "severity": "low",
        "advice": (
            'Disconnect the battery, clean the terminals and clamps with baking soda and '
            'water and a wire brush, reconnect and apply terminal grease.'
        ),
    },
    "BAT_LOOSE_TERMINAL": {
        "name": 'Loose battery terminal clamp',
        "category": "battery",
        "severity": "low",
        "advice": (
            'Tighten or replace the clamp. A loose terminal can cut power while driving.'
        ),
    },
    "BAT_ALTERNATOR_FAILURE": {
        "name": 'Failed alternator',
        "category": "battery",
        "severity": "high",
        "advice": (
            'Replace or rebuild the alternator. Avoid long drives because the car runs only '
            'on battery charge.'
        ),
    },
    "BAT_ALTERNATOR_BELT_SLIP": {
        "name": 'Slipping alternator belt',
        "category": "battery",
        "severity": "medium",
        "advice": (
            'Replace the drive belt and check the tensioner and pulleys.'
        ),
    },
    "BAT_OVERCHARGING_REGULATOR": {
        "name": 'Overcharging (voltage regulator fault)',
        "category": "battery",
        "severity": "critical",
        "advice": (
            'Disconnect the charging system and have the regulator or alternator replaced. '
            'Overcharging can boil the battery and damage electronics. Treat a swollen '
            'battery as a hazard.'
        ),
    },
    "BAT_PARASITIC_DRAIN": {
        "name": 'Parasitic battery drain',
        "category": "battery",
        "severity": "medium",
        "advice": (
            'Pull fuses one at a time while watching the ammeter to find the circuit that '
            'draws current, then repair the faulty module or relay.'
        ),
    },
    "BAT_SULFATION_SHORT_TRIPS": {
        "name": 'Sulfated battery from short trips',
        "category": "battery",
        "severity": "low",
        "advice": (
            'Fully charge the battery with a smart charger, test it, and take longer drives '
            'weekly. Replace it if it will not hold charge.'
        ),
    },
    "BAT_STARTER_CABLE_RESISTANCE": {
        "name": 'High resistance in battery cables or ground',
        "category": "battery",
        "severity": "medium",
        "advice": (
            'Clean or replace the battery cables and ground strap. Do a voltage drop test '
            'across each cable while cranking.'
        ),
    },
    "BAT_CELL_SHORT": {
        "name": 'Internally shorted battery cell',
        "category": "battery",
        "severity": "high",
        "advice": (
            'Replace the battery. Do not charge it unattended because a shorted cell can '
            'overheat.'
        ),
    },
    "FUE_FUEL_DELIVERY_FAILURE": {
        "name": 'No fuel delivery (pump relay or pump circuit)',
        "category": "fuel_system",
        "severity": "high",
        "advice": (
            'Check the fuel pump fuse and relay first, then the wiring and the pump itself. '
            'Also check for a crank sensor signal if the injectors are silent.'
        ),
    },
    "FUE_PUMP_WEAK": {
        "name": 'Weak fuel pump',
        "category": "fuel_system",
        "severity": "high",
        "advice": (
            'Test fuel pressure and volume under load. Replace the fuel pump and strainer, '
            'and keep the tank above a quarter full.'
        ),
    },
    "FUE_FILTER_CLOGGED": {
        "name": 'Clogged fuel filter',
        "category": "fuel_system",
        "severity": "medium",
        "advice": (
            'Replace the fuel filter and recheck pressure. Follow the service interval from '
            'now on.'
        ),
    },
    "FUE_PRESSURE_LEAKDOWN": {
        "name": 'Fuel pressure leak-down (check valve or regulator)',
        "category": "fuel_system",
        "severity": "medium",
        "advice": (
            'Check the pump check valve, injectors and regulator. Cycle the key twice '
            'before starting as a temporary workaround.'
        ),
    },
    "FUE_INJECTOR_LEAK": {
        "name": 'Leaking injector or fuel rail seal',
        "category": "fuel_system",
        "severity": "critical",
        "advice": (
            'Fire risk. Do not drive. Replace the injector O-rings or injector, and check '
            'the rail and lines for leaks.'
        ),
    },
    "FUE_INJECTOR_CLOGGED": {
        "name": 'Clogged fuel injectors',
        "category": "fuel_system",
        "severity": "medium",
        "advice": (
            'Clean the injectors professionally or replace them. Check for a vacuum leak, '
            'which can produce the same lean code.'
        ),
    },
    "FUE_LINE_LEAK": {
        "name": 'Leaking fuel line or fitting',
        "category": "fuel_system",
        "severity": "critical",
        "advice": (
            'Fire hazard. Stop driving and have the car towed. Replace the damaged line or '
            'fitting.'
        ),
    },
    "FUE_WATER_CONTAMINATION": {
        "name": 'Water or debris in the fuel',
        "category": "fuel_system",
        "severity": "high",
        "advice": (
            'Drain the tank and lines, replace the fuel filter, and refill with fresh fuel. '
            'Clean or replace the pump strainer.'
        ),
    },
    "FUE_EVAP_LEAK": {
        "name": 'EVAP system leak',
        "category": "fuel_system",
        "severity": "low",
        "advice": (
            'Replace the fuel cap first, clear the code and recheck. If it returns, smoke- '
            'test the EVAP lines and purge valve.'
        ),
    },
    "FUE_REGULATOR_FAULT": {
        "name": 'Faulty fuel pressure regulator',
        "category": "fuel_system",
        "severity": "medium",
        "advice": (
            'Replace the fuel pressure regulator and check the vacuum hose for fuel. Fuel '
            'in the hose means the diaphragm has failed.'
        ),
    },
    "IGN_WORN_PLUGS": {
        "name": 'Worn spark plugs',
        "category": "ignition",
        "severity": "low",
        "advice": (
            'Replace all spark plugs with the specified type and gap.'
        ),
    },
    "IGN_COIL_FAILURE": {
        "name": 'Failed ignition coil',
        "category": "ignition",
        "severity": "high",
        "advice": (
            'A flashing check engine light means severe misfire that can melt the catalytic '
            'converter. Replace the failed coil and inspect the spark plug.'
        ),
    },
    "IGN_PLUG_WIRE_FAULT": {
        "name": 'Defective spark plug wires',
        "category": "ignition",
        "severity": "medium",
        "advice": (
            'Replace the wire set. Do not replace them one at a time with mixed brands.'
        ),
    },
    "IGN_DISTRIBUTOR_CAP_FAULT": {
        "name": 'Cracked distributor cap',
        "category": "ignition",
        "severity": "medium",
        "advice": (
            'Replace the distributor cap and rotor together.'
        ),
    },
    "IGN_CRANK_SENSOR_FAILURE": {
        "name": 'Failed crankshaft position sensor',
        "category": "ignition",
        "severity": "high",
        "advice": (
            'Replace the crankshaft position sensor and check its wiring and connector. The '
            'engine will not start without this signal.'
        ),
    },
    "IGN_CAM_SENSOR_FAULT": {
        "name": 'Camshaft position sensor fault',
        "category": "ignition",
        "severity": "medium",
        "advice": (
            'Replace the camshaft position sensor and check the connector. Verify that cam '
            'timing is correct if the code returns.'
        ),
    },
    "IGN_TIMING_INCORRECT": {
        "name": 'Ignition timing out of specification',
        "category": "ignition",
        "severity": "medium",
        "advice": (
            'Reset the timing to specification and check the timing belt or distributor for '
            'slip or wear.'
        ),
    },
    "IGN_MODULE_HEAT_FAILURE": {
        "name": 'Ignition module failing when hot',
        "category": "ignition",
        "severity": "high",
        "advice": (
            'Replace the ignition module and apply thermal paste on its mounting surface.'
        ),
    },
    "IGN_PRE_IGNITION": {
        "name": 'Pre-ignition or detonation damage',
        "category": "ignition",
        "severity": "critical",
        "advice": (
            'Stop driving hard. Check the fuel grade, spark plug heat range, timing and '
            'cooling. Detonation can crack pistons.'
        ),
    },
    "IGN_FOULED_PLUGS_CARBON": {
        "name": 'Carbon-fouled spark plugs',
        "category": "ignition",
        "severity": "low",
        "advice": (
            'Replace the plugs and find out why they foul: rich mixture, short trips or the '
            'wrong heat range.'
        ),
    },
    "COO_THERMOSTAT_STUCK_CLOSED": {
        "name": 'Thermostat stuck closed',
        "category": "cooling",
        "severity": "high",
        "advice": (
            'Stop and let the engine cool. Replace the thermostat and top up the coolant. '
            'Overheating can warp the cylinder head.'
        ),
    },
    "COO_THERMOSTAT_STUCK_OPEN": {
        "name": 'Thermostat stuck open',
        "category": "cooling",
        "severity": "low",
        "advice": (
            'Replace the thermostat. An engine that never warms up wastes fuel and wears '
            'faster.'
        ),
    },
    "COO_HOSE_LEAK": {
        "name": 'Leaking or deteriorated coolant hose',
        "category": "cooling",
        "severity": "high",
        "advice": (
            'Replace the damaged hose and clamps, refill and bleed the system, then '
            'pressure-test.'
        ),
    },
    "COO_RADIATOR_PRESSURE_LOSS": {
        "name": 'Radiator leak or failed cap (pressure loss)',
        "category": "cooling",
        "severity": "high",
        "advice": (
            'Replace the radiator cap, then pressure-test. Replace the radiator if it '
            'leaks.'
        ),
    },
    "COO_WATER_PUMP_FAILURE": {
        "name": 'Failing water pump',
        "category": "cooling",
        "severity": "high",
        "advice": (
            'Replace the water pump and the drive belt, and refill with fresh coolant. '
            'Replace the timing belt too if the pump is belt driven.'
        ),
    },
    "COO_ELECTRIC_FAN_FAILURE": {
        "name": 'Electric cooling fan not working',
        "category": "cooling",
        "severity": "high",
        "advice": (
            'Check the fan fuse, relay, temperature switch and motor. Avoid idling in '
            'traffic until it is fixed.'
        ),
    },
    "COO_FAN_CLUTCH_FAILURE": {
        "name": 'Failing fan clutch',
        "category": "cooling",
        "severity": "medium",
        "advice": (
            'Replace the fan clutch. A free-spinning clutch gives too little airflow at low '
            'speed.'
        ),
    },
    "COO_RADIATOR_BLOCKED": {
        "name": 'Blocked radiator',
        "category": "cooling",
        "severity": "high",
        "advice": (
            'Clean the fins from the back with water, flush the system and replace the '
            'coolant. Replace the radiator if the cold spots remain.'
        ),
    },
    "COO_TEMP_SENSOR_FAULT": {
        "name": 'Faulty coolant temperature sensor',
        "category": "cooling",
        "severity": "medium",
        "advice": (
            'Replace the coolant temperature sensor and check the wiring. A bad sensor can '
            'stop the ECU from switching the fan on.'
        ),
    },
    "COO_HEAD_GASKET_COOLANT_PATH": {
        "name": 'Combustion gas in cooling system',
        "category": "cooling",
        "severity": "critical",
        "advice": (
            'Stop driving. The head gasket or cylinder head has likely failed. Confirm with '
            'a compression and leak-down test and repair immediately.'
        ),
    },
    "BRK_PADS_WORN": {
        "name": 'Worn brake pads',
        "category": "brake",
        "severity": "high",
        "advice": (
            'Replace the pads on both wheels of the axle and check the rotors. Do not delay '
            'because stopping distances are longer.'
        ),
    },
    "BRK_METAL_ON_METAL": {
        "name": 'Pads worn to the backing plate',
        "category": "brake",
        "severity": "critical",
        "advice": (
            'Stop driving. Replace pads and rotors on the axle. Braking power is badly '
            'reduced.'
        ),
    },
    "BRK_ROTORS_WARPED": {
        "name": 'Warped brake rotors',
        "category": "brake",
        "severity": "medium",
        "advice": (
            'Resurface or replace the rotors if above the minimum thickness, and fit new '
            'pads. Check wheel nut torque.'
        ),
    },
    "BRK_AIR_IN_SYSTEM": {
        "name": 'Air in the brake hydraulic system',
        "category": "brake",
        "severity": "high",
        "advice": (
            'Bleed all four brakes with fresh fluid, starting from the wheel farthest from '
            'the master cylinder. Check for leaks that let air in.'
        ),
    },
    "BRK_MASTER_CYLINDER_FAILURE": {
        "name": 'Failing master cylinder',
        "category": "brake",
        "severity": "critical",
        "advice": (
            'Do not drive. Replace the master cylinder, bleed the system and inspect the '
            'lines.'
        ),
    },
    "BRK_BOOSTER_FAILURE": {
        "name": 'Brake booster failure',
        "category": "brake",
        "severity": "high",
        "advice": (
            'Check the booster vacuum hose and check valve first, then replace the booster. '
            'Braking still works but needs much more pedal force.'
        ),
    },
    "BRK_CALIPER_SEIZED": {
        "name": 'Seized brake caliper',
        "category": "brake",
        "severity": "high",
        "advice": (
            'Replace the caliper, pads and rotor on that side, and check the brake hose. Do '
            'not drive far because the brakes can overheat.'
        ),
    },
    "BRK_HOSE_DETERIORATION": {
        "name": 'Deteriorated brake hose or wheel leak',
        "category": "brake",
        "severity": "high",
        "advice": (
            'Replace the flexible hose or the leaking wheel cylinder, then bleed the '
            'brakes. A swollen hose can trap pressure and cause drag.'
        ),
    },
    "BRK_ABS_SENSOR_FAULT": {
        "name": 'ABS wheel sensor or pump fault',
        "category": "brake",
        "severity": "medium",
        "advice": (
            'Clean or replace the wheel speed sensor and inspect its wiring and tone ring. '
            'Normal brakes work, but ABS and traction control are off.'
        ),
    },
    "BRK_PARKING_BRAKE_FAULT": {
        "name": 'Parking brake fault',
        "category": "brake",
        "severity": "medium",
        "advice": (
            'Replace the parking cable and rear shoes or drums, then adjust. Park in gear '
            'on slopes until fixed.'
        ),
    },
    "TRN_LOW_FLUID_LEAK": {
        "name": 'Low transmission fluid due to leak',
        "category": "transmission",
        "severity": "high",
        "advice": (
            'Top up with the correct fluid, replace the leaking pan gasket or seal, and '
            'recheck. Running low causes slipping and burnt clutches.'
        ),
    },
    "TRN_CLUTCH_PACK_WEAR": {
        "name": 'Worn automatic transmission clutch packs',
        "category": "transmission",
        "severity": "critical",
        "advice": (
            'Internal wear. Stop heavy driving. A transmission rebuild or replacement is '
            'likely needed. A fluid change will not fix it.'
        ),
    },
    "TRN_SOLENOID_FAULT": {
        "name": 'Faulty shift solenoid',
        "category": "transmission",
        "severity": "medium",
        "advice": (
            'Replace the shift solenoid or solenoid pack, check the wiring harness, and '
            'change the fluid.'
        ),
    },
    "TRN_TORQUE_CONVERTER_LOCKUP": {
        "name": 'Torque converter lock-up fault',
        "category": "transmission",
        "severity": "medium",
        "advice": (
            'Change the transmission fluid and filter with the correct fluid. If the '
            'shudder remains, replace the converter or the lock-up solenoid.'
        ),
    },
    "TRN_SPEED_SENSOR_FAULT": {
        "name": 'Transmission speed sensor fault',
        "category": "transmission",
        "severity": "medium",
        "advice": (
            'Replace the input or output speed sensor and check the connector.'
        ),
    },
    "TRN_CLUTCH_WORN": {
        "name": 'Worn clutch',
        "category": "transmission",
        "severity": "high",
        "advice": (
            'Replace the clutch disc, pressure plate and release bearing, and resurface or '
            'replace the flywheel.'
        ),
    },
    "TRN_RELEASE_BEARING_FAULT": {
        "name": 'Faulty clutch release bearing',
        "category": "transmission",
        "severity": "medium",
        "advice": (
            'Replace the release bearing. Do it together with the clutch because the '
            'gearbox must be removed anyway.'
        ),
    },
    "TRN_CLUTCH_HYDRAULIC_FAULT": {
        "name": 'Clutch hydraulic leak',
        "category": "transmission",
        "severity": "high",
        "advice": (
            'Replace the clutch master or slave cylinder, bleed the system and check the '
            'fluid level.'
        ),
    },
    "TRN_LINKAGE_OR_MOUNT_WEAR": {
        "name": 'Worn shift linkage or transmission mount',
        "category": "transmission",
        "severity": "low",
        "advice": (
            'Replace worn linkage bushings and the broken mount, then check the gear '
            'selection.'
        ),
    },
    "TRN_LOW_LINE_PRESSURE": {
        "name": 'Low transmission line pressure',
        "category": "transmission",
        "severity": "high",
        "advice": (
            'Check the fluid level and filter, then the pump. Internal seals or the oil '
            'pump may need replacing.'
        ),
    },
    "ELE_STARTER_DRIVE_FAILURE": {
        "name": 'Starter drive (Bendix) failure',
        "category": "electrical",
        "severity": "high",
        "advice": (
            'Replace the starter motor and inspect the flywheel ring gear for damaged '
            'teeth.'
        ),
    },
    "ELE_STARTER_CIRCUIT_RESISTANCE": {
        "name": 'High resistance in starter circuit',
        "category": "electrical",
        "severity": "medium",
        "advice": (
            'Clean and tighten the starter cable connections and ground points, then repeat '
            'the voltage drop test.'
        ),
    },
    "ELE_SHORT_CIRCUIT_FUSE": {
        "name": 'Short circuit blowing a fuse',
        "category": "electrical",
        "severity": "critical",
        "advice": (
            'Fire risk. Disconnect the battery. Trace the circuit, repair the chafed wire '
            'and use only the specified fuse rating.'
        ),
    },
    "ELE_RELAY_FAILURE": {
        "name": 'Failed relay',
        "category": "electrical",
        "severity": "medium",
        "advice": (
            'Swap in an identical relay to test, replace the faulty relay and check the '
            'fuse.'
        ),
    },
    "ELE_BULB_FAILURE": {
        "name": 'Burnt-out bulb',
        "category": "electrical",
        "severity": "low",
        "advice": (
            'Replace the bulb in pairs where possible. Fast flashing signals usually mean a '
            'bulb on that side is out.'
        ),
    },
    "ELE_BLOWER_MOTOR_FAULT": {
        "name": 'Blower motor or resistor fault',
        "category": "electrical",
        "severity": "low",
        "advice": (
            'Replace the blower resistor first, then the switch or motor if still dead.'
        ),
    },
    "ELE_RODENT_WIRING_DAMAGE": {
        "name": 'Rodent-damaged wiring',
        "category": "electrical",
        "severity": "medium",
        "advice": (
            'Inspect and repair the harness with proper solder and heat-shrink splices, and '
            'clear nests from the engine bay.'
        ),
    },
    "ELE_SENSOR_CIRCUIT_FAULT": {
        "name": 'Shared sensor circuit or ground fault',
        "category": "electrical",
        "severity": "medium",
        "advice": (
            'Multiple sensor codes together point to a shared wiring, ground or reference- '
            'voltage fault. Check these before replacing sensors.'
        ),
    },
    "ELE_MODULE_COMMUNICATION_FAULT": {
        "name": 'Module or CAN bus communication fault',
        "category": "electrical",
        "severity": "high",
        "advice": (
            'Check module power and grounds, then inspect the CAN wiring. A scan tool is '
            'needed to find the silent module.'
        ),
    },
    "ELE_WIPER_MOTOR_OR_GROUND_FAULT": {
        "name": 'Wiper motor, switch or ground fault',
        "category": "electrical",
        "severity": "low",
        "advice": (
            'Clean the ground connections and test the switch, then replace the wiper motor '
            'if it still runs slowly.'
        ),
    },
    "EXH_MUFFLER_RUSTED": {
        "name": 'Rusted-through muffler',
        "category": "exhaust",
        "severity": "low",
        "advice": (
            'Replace the muffler or the pipe section. Check the rest of the system for '
            'leaks.'
        ),
    },
    "EXH_CATALYST_BLOCKED": {
        "name": 'Blocked catalytic converter',
        "category": "exhaust",
        "severity": "high",
        "advice": (
            'Replace the catalytic converter and find out why it failed (misfires or oil or '
            'coolant burning), or the new unit will fail too.'
        ),
    },
    "EXH_CATALYST_DEGRADED": {
        "name": 'Degraded catalytic converter',
        "category": "exhaust",
        "severity": "medium",
        "advice": (
            'Check for exhaust leaks and engine faults first, then replace the catalytic '
            'converter if the code remains.'
        ),
    },
    "EXH_MANIFOLD_LEAK": {
        "name": 'Exhaust manifold leak',
        "category": "exhaust",
        "severity": "medium",
        "advice": (
            'Replace the manifold gasket, and replace the manifold if it is cracked. Use '
            'new studs or bolts.'
        ),
    },
    "EXH_FLEX_PIPE_LEAK": {
        "name": 'Cracked exhaust flex pipe',
        "category": "exhaust",
        "severity": "high",
        "advice": (
            'Exhaust fumes can enter the cabin. Replace the flex pipe and ventilate the car '
            'until fixed.'
        ),
    },
    "EXH_HANGER_OR_BAFFLE_FAILURE": {
        "name": 'Broken exhaust hanger or loose baffle',
        "category": "exhaust",
        "severity": "low",
        "advice": (
            'Replace the rubber hangers and, if the baffle is loose inside, the muffler.'
        ),
    },
    "EXH_EGR_VALVE_STUCK": {
        "name": 'Stuck EGR valve',
        "category": "exhaust",
        "severity": "medium",
        "advice": (
            'Clean the EGR valve and passages, and replace the valve if it sticks again.'
        ),
    },
    "EXH_DPF_BLOCKED": {
        "name": 'Blocked diesel particulate filter',
        "category": "exhaust",
        "severity": "high",
        "advice": (
            'Start a forced regeneration with a scan tool, or replace the DPF if it is '
            'beyond cleaning. Check the injectors and EGR as the root cause.'
        ),
    },
    "SUS_WORN_SHOCKS": {
        "name": 'Worn shock absorbers or strut mounts',
        "category": "suspension",
        "severity": "medium",
        "advice": (
            'Replace the shocks or struts in pairs on the axle, with new mounts and bump '
            'stops.'
        ),
    },
    "SUS_BALL_JOINT_BUSHING_WEAR": {
        "name": 'Worn ball joints, bushings or sway bar links',
        "category": "suspension",
        "severity": "high",
        "advice": (
            'A failed ball joint can separate. Replace worn joints, bushings and links, '
            'then align.'
        ),
    },
    "SUS_TIE_ROD_ALIGNMENT": {
        "name": 'Worn tie rod ends and misalignment',
        "category": "suspension",
        "severity": "high",
        "advice": (
            'Replace the worn tie rod ends and do a four-wheel alignment. Replace tyres '
            'with abnormal wear.'
        ),
    },
    "SUS_WHEEL_BEARING_FAILURE": {
        "name": 'Failing wheel bearing',
        "category": "suspension",
        "severity": "high",
        "advice": (
            'Replace the wheel bearing or hub assembly soon. A seized bearing can lock or '
            'detach the wheel.'
        ),
    },
    "SUS_CV_JOINT_FAILURE": {
        "name": 'Worn CV joint',
        "category": "suspension",
        "severity": "medium",
        "advice": (
            'Replace the CV joint or axle and the boot. A torn boot lets grease out and '
            'dirt in.'
        ),
    },
    "SUS_BROKEN_SPRING": {
        "name": 'Broken coil spring',
        "category": "suspension",
        "severity": "high",
        "advice": (
            'Replace the spring in pairs on the axle and check the mounts and bump stops. A '
            'broken spring can puncture a tyre.'
        ),
    },
    "SUS_POWER_STEERING_FAULT": {
        "name": 'Power steering pump, belt or leak fault',
        "category": "suspension",
        "severity": "medium",
        "advice": (
            'Top up the correct fluid, replace the belt, and repair the leak at the rack or '
            'hose. Replace the pump if it still whines.'
        ),
    },
    NO_DIAGNOSIS: {
        "name": "No diagnosis found",
        "category": "none",
        "severity": "low",
        "advice": (
            "The reported symptoms do not match any known fault pattern. Add more "
            "symptoms or inspection results, or have a qualified mechanic inspect the car."
        ),
    },
}



def get_diagnosis(code):
    """Return the diagnosis record for ``code`` (falls back to NO_DIAGNOSIS)."""
    return DIAGNOSES.get(code, DIAGNOSES[NO_DIAGNOSIS])
