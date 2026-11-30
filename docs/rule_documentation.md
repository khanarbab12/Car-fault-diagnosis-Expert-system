# Rule documentation

The knowledge base holds **100 specific rules** (R001 to R100) over **300 assertions** (A001 to A300),
plus one fallback rule (RFB) that reports *No diagnosis found*. Rule IDs, conditions, saliences and
diagnoses below are checked against `data/rule_catalog.csv`. The runtime matcher is implemented locally
in `engine/rule_engine.py` and has no third-party rule-engine dependency.

## How a rule works

- **IF part**: 3 to 5 assertions that must all be true (symptoms reported by the driver and observations from inspection).
- **THEN part**: a diagnosis code, with repair advice and severity from `knowledge_base/diagnoses.py`.
- **Salience** (10 to 100): priority when several rules are ready to fire.
- **Rule-match score** is a heuristic computed from the number of conditions and salience. It is not a calibrated probability (see `engine/conflict_resolution.py`).

## Runtime matching and score interpretation

The local matcher evaluates every declared fact pattern, fires each matching specific rule once in descending
salience order, and evaluates the negated fallback rule last. The `confidence` field is retained for API
compatibility, but interfaces label it as a **rule-match score**: the formula is a ranking heuristic and has
not been calibrated against real repair outcomes. Separate safety alerts are triggered directly from risky
selected assertions, so a missing multi-condition rule match cannot suppress an immediate warning.

## Summary

| Group | Rules | IDs | Assertions |
|---|---|---|---|
| Engine | 15 | R001-R015 | 30 |
| Battery & Charging | 10 | R016-R025 | 30 |
| Fuel System | 10 | R026-R035 | 30 |
| Ignition System | 10 | R036-R045 | 30 |
| Cooling System | 10 | R046-R055 | 30 |
| Brake System | 10 | R056-R065 | 30 |
| Transmission & Clutch | 10 | R066-R075 | 30 |
| Electrical System | 10 | R076-R085 | 30 |
| Exhaust & Emissions | 8 | R086-R093 | 30 |
| Suspension & Steering | 7 | R094-R100 | 30 |
| **Total** | **100** | R001-R100 | **300** |

## Engine (15 rules)

Mechanical engine faults: gasket, bearing, ring, valve and timing problems plus oil-related conditions.

Source file: `knowledge_base/rules/engine_rules.py`

| Rule | Diagnosis | Severity | Salience | IF (all must be true) |
|---|---|---|---|---|
| R001 | Blown head gasket | critical | 95 | Persistent white smoke; Milky oil on dipstick; Two adjacent cylinders low |
| R002 | Worn piston rings | high | 80 | Blue smoke from exhaust; High oil consumption; Low compression in all cylinders; Loss of engine power |
| R003 | Leaking valve stem seals | medium | 60 | Blue smoke on start-up; High oil consumption; Oil-fouled spark plugs |
| R004 | Worn connecting rod or main bearings | critical | 100 | Deep knocking from engine; Oil pressure warning light; Low oil pressure on gauge |
| R005 | Engine running low on oil | critical | 90 | Oil pressure warning light; Oil level below minimum; Oil leak visible |
| R006 | Stretched timing chain or worn tensioner | high | 85 | Rattle on cold start; Cam/crank correlation code; Check engine light on; Rough idle |
| R007 | Noisy hydraulic lifters from dirty oil | low | 50 | Ticking from top of engine; Oil change overdue; Sludge under oil cap |
| R008 | Burnt or leaking exhaust valve | high | 70 | Cylinder misfire code; Low compression in one cylinder; Misfire under load |
| R009 | Intake vacuum leak | medium | 55 | Rough idle; Stalls at idle; Low or unsteady vacuum |
| R010 | Oil sludge build-up | medium | 65 | Sludge under oil cap; Oil change overdue; Oil pressure warning light |
| R011 | General engine wear (high mileage) | medium | 45 | High oil consumption; Loss of engine power; High fuel consumption; Rough idle |
| R012 | Timing belt or chain jumped a tooth | critical | 92 | Engine cranks but does not start; Cam/crank correlation code; Check engine light on |
| R013 | Leaking valve cover or crank seal | low | 50 | Oil leak visible; Oil level below minimum; High oil consumption |
| R014 | Idle control or throttle body fault | low | 40 | Stalls at idle; Rough idle; Check engine light on; Hesitation on acceleration |
| R015 | Engine running rich | medium | 45 | Black smoke from exhaust; High fuel consumption; Check engine light on; Hesitation on acceleration |

## Battery & Charging (10 rules)

Battery condition, terminals, alternator output, belt drive and electrical drain.

Source file: `knowledge_base/rules/battery_rules.py`

| Rule | Diagnosis | Severity | Salience | IF (all must be true) |
|---|---|---|---|---|
| R016 | Weak, aged battery | medium | 75 | Slow cranking; Battery over 4 years old; Fails load test; Under 12.0 V engine off |
| R017 | Corroded battery terminals | low | 60 | Clicking, no crank; Corroded terminals; Flickering electrics |
| R018 | Loose battery terminal clamp | low | 55 | Loose terminal clamp; Radio or clock resets; Dash lights dead |
| R019 | Failed alternator | high | 90 | Battery warning light; Under 13.5 V running; No alternator output; Dies while driving |
| R020 | Slipping alternator belt | medium | 65 | Alternator whine; Loose or glazed alternator belt; Dim headlights |
| R021 | Overcharging (voltage regulator fault) | critical | 85 | Over 15.0 V running; Swollen battery case; Rotten-egg or burning smell; Low electrolyte |
| R022 | Parasitic battery drain | medium | 70 | Battery dies overnight; Parasitic drain; Runs fine after a jump |
| R023 | Sulfated battery from short trips | low | 50 | Mostly short trips; Needs jump start; Hot climate use |
| R024 | High resistance in battery cables or ground | medium | 60 | Hot starter cables; Slow cranking; Corroded ground strap; Slow power windows |
| R025 | Internally shorted battery cell | high | 60 | Fails load test; Under 12.0 V engine off; Rotten-egg or burning smell |

## Fuel System (10 rules)

Fuel delivery, pressure, injectors, contamination, lines and EVAP leaks.

Source file: `knowledge_base/rules/fuel_system_rules.py`

| Rule | Diagnosis | Severity | Salience | IF (all must be true) |
|---|---|---|---|---|
| R026 | No fuel delivery (pump relay or pump circuit) | high | 90 | Long cranking before start; No pump prime sound; No injector pulse |
| R027 | Weak fuel pump | high | 75 | Whine from fuel tank; Power loss on hills; Low fuel pressure; Dies when cornering or low tank |
| R028 | Clogged fuel filter | medium | 70 | Fuel filter overdue; Low fuel flow; Hesitation under acceleration |
| R029 | Fuel pressure leak-down (check valve or regulator) | medium | 65 | Hard starting; Pressure drops after shut-off; Hard to restart when hot |
| R030 | Leaking injector or fuel rail seal | critical | 80 | Leaking injector; Fuel smell outside; Poor fuel economy |
| R031 | Clogged fuel injectors | medium | 60 | Poor spray pattern; Lean code stored; High fuel trim; Stalls on acceleration |
| R032 | Leaking fuel line or fitting | critical | 95 | Wet fuel line; Fuel smell in cabin; Fuel smell outside |
| R033 | Water or debris in the fuel | high | 75 | Water in fuel; Debris in tank; Sputtering at highway speed |
| R034 | EVAP system leak | low | 30 | EVAP code stored; Loose or damaged fuel cap; Fuel smell outside |
| R035 | Faulty fuel pressure regulator | medium | 60 | Rich code stored; Fuel in vacuum line; Surging at steady speed; Poor fuel economy |

## Ignition System (10 rules)

Spark plugs, coils, wires, distributor parts, crank and cam sensors, timing and detonation.

Source file: `knowledge_base/rules/ignition_rules.py`

| Rule | Diagnosis | Severity | Salience | IF (all must be true) |
|---|---|---|---|---|
| R036 | Worn spark plugs | low | 70 | Misfire when accelerating; Worn spark plugs; Plugs overdue; Poor acceleration |
| R037 | Failed ignition coil | high | 85 | Flashing check engine light; No spark on one cylinder; Coil resistance out of spec; Ignition coil code |
| R038 | Defective spark plug wires | medium | 60 | Misfire in wet weather; Cracked plug wires; Weak spark; Rough idle |
| R039 | Cracked distributor cap | medium | 60 | Cracked distributor cap; Misfire in wet weather; Hard starting |
| R040 | Failed crankshaft position sensor | high | 92 | Cranks but never fires; No spark on all cylinders; Crank sensor code; Tachometer jumps |
| R041 | Camshaft position sensor fault | medium | 65 | Cam sensor code; Hard starting; Rough idle |
| R042 | Ignition timing out of specification | medium | 75 | Ignition timing incorrect; Backfire through intake; Higher fuel use |
| R043 | Ignition module failing when hot | high | 80 | Module fails when hot; Stalls when hot; No spark on all cylinders |
| R044 | Pre-ignition or detonation damage | critical | 88 | Melted plug electrodes; Pinging under load; Knock sensor code |
| R045 | Carbon-fouled spark plugs | low | 50 | Carbon-fouled plugs; Shaking at idle; Higher fuel use; Single-cylinder misfire code |

## Cooling System (10 rules)

Overheating and slow warm-up: thermostat, hoses, radiator, pump, fans, sensor and gasket-related coolant faults.

Source file: `knowledge_base/rules/cooling_rules.py`

| Rule | Diagnosis | Severity | Salience | IF (all must be true) |
|---|---|---|---|---|
| R046 | Thermostat stuck closed | high | 88 | Engine overheating; Temperature gauge high; Thermostat stuck closed |
| R047 | Thermostat stuck open | low | 40 | Engine never warms up; Heater blows cold; Thermostat stuck open |
| R048 | Leaking or deteriorated coolant hose | high | 75 | Coolant level low; Swollen or cracked hose; Coolant puddle under car; Sweet coolant smell |
| R049 | Radiator leak or failed cap (pressure loss) | high | 75 | Radiator leak; Radiator cap fails test; Coolant warning light |
| R050 | Failing water pump | high | 85 | Water pump weep hole leak; Water pump shaft play; Whine from engine front; Slipping drive belt |
| R051 | Electric cooling fan not working | high | 80 | Electric fan not running; Overheats only at idle; Temperature gauge high |
| R052 | Failing fan clutch | medium | 65 | Fan clutch spins freely; Overheats only at idle; Loud cooling fan |
| R053 | Blocked radiator | high | 70 | Radiator cold spots; Radiator fins blocked; Overheats at speed; Rusty or sludgy coolant |
| R054 | Faulty coolant temperature sensor | medium | 55 | Coolant temp sensor code; Erratic temperature gauge; Electric fan not running |
| R055 | Combustion gas in cooling system | critical | 90 | Exhaust gas in coolant; Coolant loss, no visible leak; Engine overheating; Steam from hood |

## Brake System (10 rules)

Pads, rotors, hydraulics, booster, calipers, ABS and the parking brake.

Source file: `knowledge_base/rules/brake_rules.py`

| Rule | Diagnosis | Severity | Salience | IF (all must be true) |
|---|---|---|---|---|
| R056 | Worn brake pads | high | 70 | Squealing when braking; Pads below 3 mm; Longer stopping distance; Brake warning light |
| R057 | Pads worn to the backing plate | critical | 95 | Grinding when braking; Pads below 3 mm; Scored rotors |
| R058 | Warped brake rotors | medium | 60 | Steering wheel shakes when braking; Pulsating pedal; Warped rotors |
| R059 | Air in the brake hydraulic system | high | 75 | Spongy brake pedal; Air in brake lines; Old or dark fluid |
| R060 | Failing master cylinder | critical | 95 | Pedal sinks to floor; Fluid leak at master cylinder; Brake fluid low |
| R061 | Brake booster failure | high | 85 | Hard brake pedal; No booster assist; Longer stopping distance |
| R062 | Seized brake caliper | high | 80 | Pulls to one side when braking; Sticking caliper; One wheel much hotter; Uneven pad wear |
| R063 | Deteriorated brake hose or wheel leak | high | 70 | Swollen brake hose; Fluid leak at wheel; Brakes drag |
| R064 | ABS wheel sensor or pump fault | medium | 45 | ABS warning light; Wheel speed sensor code; ABS pump code |
| R065 | Parking brake fault | medium | 50 | Weak parking brake; Seized parking cable; Rear shoes worn |

## Transmission & Clutch (10 rules)

Automatic and manual gearbox faults, fluid condition, sensors, clutch and linkage.

Source file: `knowledge_base/rules/transmission_rules.py`

| Rule | Diagnosis | Severity | Salience | IF (all must be true) |
|---|---|---|---|---|
| R066 | Low transmission fluid due to leak | high | 80 | Gears slipping; Fluid level low; Visible fluid leak; Pan gasket leaking |
| R067 | Worn automatic transmission clutch packs | critical | 90 | Burnt fluid; Metal in fluid; Gears slipping; Delayed engagement |
| R068 | Faulty shift solenoid | medium | 70 | Harsh shifts; Shift solenoid code; Stuck in limp mode |
| R069 | Torque converter lock-up fault | medium | 65 | Shudder at cruising speed; Torque converter clutch code; Filter never changed |
| R070 | Transmission speed sensor fault | medium | 55 | Speed sensor code; Gear ratio code; Stuck in limp mode |
| R071 | Worn clutch | high | 85 | Clutch slipping; Clutch disc worn; Flywheel hot spots; Burning smell |
| R072 | Faulty clutch release bearing | medium | 60 | Release bearing noise; Stiff or noisy clutch pedal; Whine in gear |
| R073 | Clutch hydraulic leak | high | 70 | Grinding when shifting; Clutch hydraulic leak; Stiff or noisy clutch pedal |
| R074 | Worn shift linkage or transmission mount | low | 50 | Worn shift linkage; Broken transmission mount; Clunk when engaging; Pops out of gear |
| R075 | Low transmission line pressure | high | 85 | Low line pressure; No reverse; Whine in gear |

## Electrical System (10 rules)

Starter circuit, fuses, relays, lighting, blower, wiring damage, sensor circuits and module communication.

Source file: `knowledge_base/rules/electrical_rules.py`

| Rule | Diagnosis | Severity | Salience | IF (all must be true) |
|---|---|---|---|---|
| R076 | Starter drive (Bendix) failure | high | 82 | Starter spins, engine does not turn; Grinding when starting; Starter draws high current |
| R077 | High resistance in starter circuit | medium | 65 | Voltage drop in starter circuit; Solenoid clicks, motor silent; Corroded connector; Corroded ground point |
| R078 | Short circuit blowing a fuse | critical | 85 | Fuse keeps blowing; Short to ground; Chafed wiring; Burning plastic smell |
| R079 | Failed relay | medium | 55 | Relay does not click; Horn not working; A/C clutch will not engage; Blown fuse found |
| R080 | Burnt-out bulb | low | 35 | Headlight not working; Burnt-out bulb; Turn signals flash fast |
| R081 | Blower motor or resistor fault | low | 50 | Blower fan dead; Blower resistor open; Switch fails continuity |
| R082 | Rodent-damaged wiring | medium | 60 | Rodent damage; Instrument cluster flicker; Chafed wiring |
| R083 | Shared sensor circuit or ground fault | medium | 60 | Oxygen sensor code; MAF sensor code; Throttle position sensor code |
| R084 | Module or CAN bus communication fault | high | 70 | Lost communication code; Power windows dead; Central locking fault |
| R085 | Wiper motor, switch or ground fault | low | 45 | Slow or dead wipers; Corroded ground point; Switch fails continuity |

## Exhaust & Emissions (8 rules)

Muffler, catalytic converter, manifold, flex pipe, hangers, EGR and diesel particulate filter.

Source file: `knowledge_base/rules/exhaust_rules.py`

| Rule | Diagnosis | Severity | Salience | IF (all must be true) |
|---|---|---|---|---|
| R086 | Rusted-through muffler | low | 50 | Loud exhaust rumble; Holes in muffler or pipe; Drone at cruising speed; Persistent water or vapour |
| R087 | Blocked catalytic converter | high | 90 | Gradual power loss; High back pressure; Red-hot converter; Converter rattles when tapped |
| R088 | Degraded catalytic converter | medium | 60 | Catalyst efficiency code; Downstream O2 mirrors upstream; Rotten-egg smell; Discoloured converter |
| R089 | Exhaust manifold leak | medium | 70 | Ticking when cold; Manifold gasket soot trail; Cracked manifold |
| R090 | Cracked exhaust flex pipe | high | 85 | Cracked flex pipe; Hissing from exhaust; Exhaust smell in cabin; Leak found in smoke test |
| R091 | Broken exhaust hanger or loose baffle | low | 40 | Broken hanger; Rattle from underneath; Vibration in floor; Loose muffler baffle |
| R092 | Stuck EGR valve | medium | 60 | EGR flow code; EGR valve stuck; Stalls under heavy load |
| R093 | Blocked diesel particulate filter | high | 75 | DPF code; High DPF differential pressure; Sooty tailpipe; Failed emissions test |

## Suspension & Steering (7 rules)

Shocks, joints, tie rods, bearings, CV joints, springs and power steering.

Source file: `knowledge_base/rules/suspension_rules.py`

| Rule | Diagnosis | Severity | Salience | IF (all must be true) |
|---|---|---|---|---|
| R094 | Worn shock absorbers or strut mounts | medium | 70 | Bouncy ride; Oil leaking from shock; Fails bounce test; Nose dive when braking; Worn strut mount |
| R095 | Worn ball joints, bushings or sway bar links | high | 85 | Clunk over bumps; Ball joint play; Cracked bushings; Loose sway bar link; Steering wander |
| R096 | Worn tie rod ends and misalignment | high | 80 | Loose steering; Tie rod end play; Alignment out of spec; Uneven tyre wear; Pulls to one side |
| R097 | Failing wheel bearing | high | 90 | Wheel bearing play; Wheel wobbles when lifted; Vibration through steering wheel; Bearing noise changes in turns; Cupped tyres |
| R098 | Worn CV joint | medium | 75 | Clicking when turning; Torn CV boot; Vibration through steering wheel |
| R099 | Broken coil spring | high | 85 | Broken coil spring; Sagging corner; Excess body roll; Squeak over bumps |
| R100 | Power steering pump, belt or leak fault | medium | 65 | Power steering fluid leak; Power steering pump whine; Heavy steering; Power steering belt slipping |

## Fallback rule

`RFB` (in `fallback_rules.py`) fires with salience -1000 only when no specific rule produced a diagnosis.
It reports `NO_DIAGNOSIS` so the system never fails silently.
