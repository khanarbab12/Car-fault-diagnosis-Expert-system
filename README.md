# Car Fault Diagnosis Expert System

A Python rule-based car troubleshooting aid. It matches driver-reported symptoms and inspection findings against **100 explicit rules** and explains why each diagnosis was produced. The inference engine is a small, dependency-free forward-chaining matcher written for the fact patterns used by this project; the original diagnosis rules and expected behavior are preserved.

> **Safety notice:** This is an educational troubleshooting aid, not a certified diagnostic tool or a substitute for a qualified mechanic. A rule-match score is a ranking heuristic, not a measured probability. Safety warnings are raised directly from selected high-risk symptoms even when no diagnosis rule fully matches. Follow the vehicle owner's manual and arrange professional inspection where appropriate.

## Project contents

| Item | Count |
|---|---:|
| Vehicle subsystems | 10 |
| Assertions (symptoms + inspection findings) | **300** (30 per subsystem) |
| Specific diagnosis rules | **100** |
| Fallback rule | 1 (`RFB`) |
| Diagnosis records | 100 + fallback |
| JSON demonstration cases | 28 |
| Automated tests | **299** |

**Team members:** _(add names and roll numbers here)_

## Requirements

- Python 3.9 or newer.
- No third-party packages are needed for the command-line or Tkinter application.
- Tkinter is included with many Python distributions; some Linux installations provide it as a separate OS package.
- Streamlit is optional and installed separately using `requirements-web.txt`.
- Pytest is only needed to run the automated tests (`requirements-dev.txt`).

The former `experta` / `frozendict` runtime dependency has been removed. This avoids the legacy `frozendict==1.2` compatibility problem and allows the inference engine to run on newer Python versions without monkey-patching the standard library.

## Quick start

Create and activate a virtual environment (Linux/macOS):

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Run the CLI without installing extra packages:

```bash
python main.py
```

Open the Tkinter interface:

```bash
python main.py --gui
```

Run a one-shot diagnosis (assertion names are comma-separated):

```bash
python main.py --symptoms fue_long_crank,fue_no_pump_prime,fue_no_injector_pulse
```

Run with an explicitly empty selection to see the fallback result:

```bash
python main.py --symptoms ""
```

Install and run the optional Streamlit interface:

```bash
pip install -r requirements-web.txt
streamlit run interface/streamlit_app.py
```

Run the complete automated test suite:

```bash
pip install -r requirements-dev.txt
python -m pytest -q
```

## How it works

1. **Input layer** collects yes/no symptom and inspection findings through the CLI, Tkinter GUI, or Streamlit UI.
2. **Inference engine** (`engine/rule_engine.py`) matches facts against the 100 specific rules. Rules with higher salience fire first; each matching rule fires once per run.
3. **Conflict resolution** groups multiple supporting rules by diagnosis and ranks diagnoses using a heuristic rule-match score, then salience, severity, and diagnosis code.
4. **Fallback** (`RFB`) runs only after all specific rules and reports “No diagnosis found” when none matched.
5. **Safety checks** (`engine/safety.py`) surface warnings for selected high-risk inputs independently of rule matching—for example oil-pressure warnings, overheating, brake faults, fuel leaks, exhaust in the cabin, electrical/battery heat, wheel wobble, and a glowing catalytic converter.
6. **Explanation facility** lists each fired rule and the exact assertions that satisfied it.

### About the score

The `confidence` property remains available for backwards compatibility with the original API. It is displayed as a **rule-match score** because it is calculated from the number of rule conditions and rule salience; it has not been calibrated against real repair outcomes and must not be interpreted as the probability that a fault exists.

## Project structure

```text
car_fault_expert_system/
├── main.py                       entry point (--gui, --symptoms)
├── requirements.txt              no core third-party dependencies
├── requirements-web.txt           optional Streamlit dependency
├── requirements-dev.txt           test dependency
├── knowledge_base/
│   ├── facts.py                   300 assertion constants grouped by subsystem
│   ├── diagnoses.py               100 diagnoses + fallback
│   └── rules/                     100 rules in 10 subsystem modules + fallback
├── engine/
│   ├── rule_engine.py             dependency-free fact matcher and rule decorator
│   ├── fact_definitions.py        Symptom, Observation and Diagnosis facts
│   ├── expert_engine.py           public diagnosis engine API and input validation
│   ├── conflict_resolution.py     score validation, combination and ranking
│   └── safety.py                  safety warnings independent of diagnosis matching
├── explanation/explainer.py       diagnosis explanation and text report
├── interface/                     CLI, Tkinter, Streamlit and 300 questions
├── tests/                          regression, rule, case and edge-case tests
├── data/                           rule and assertion catalogs (CSV)
└── docs/                           rule documentation, report and architecture image
```

## Adding or changing a rule

1. Add or update assertion constants in `knowledge_base/facts.py` and their questions in `interface/questions.py`.
2. Add a diagnosis record in `knowledge_base/diagnoses.py`.
3. Add a decorated rule method in the relevant `knowledge_base/rules/` module. Conditions are conjunctive fact patterns and `salience` must be an integer.
4. Add the matching row to `data/rule_catalog.csv`.
5. Add or update JSON cases and run the full test suite. Tests verify the runtime rule patterns against the CSV catalog.

The local matcher supports the constructs used by this knowledge base: fact type/field equality, conjunction across patterns, integer salience, and negation (`NOT`) for the fallback rule. Keep new rules within those constructs unless the matcher is extended and tested.

## Limitations

- The rules cover common combustion-vehicle faults; they are not vehicle-model-specific and do not cover all EV, hybrid, body, or trim systems.
- A rule fires only when every condition is selected. Missing information produces no match rather than partial reasoning.
- The score is a heuristic and does not represent calibrated diagnostic accuracy.
- The application does not connect to an OBD-II scanner, read live sensor data, or inspect the vehicle.
- Some repair advice and threshold values vary by make, model, engine, climate, and service manual.
- Never continue driving when a safety alert indicates a potential immediate hazard; stop safely and obtain professional assistance.
