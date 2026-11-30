# Quality review and hardening notes

## Summary

The project has been reviewed and hardened while retaining the original 100 diagnosis rules, 300 assertions, 10 subsystem groups, 28 demonstration cases, and the CLI/Tkinter/optional Streamlit interfaces.

## Issues addressed

| Area | Problem / risk | Change |
|---|---|---|
| Runtime dependency | The inference engine depended on the legacy `experta` and `frozendict` packages, creating avoidable installation and Python-version compatibility risk. | Replaced the used inference features with a small local matcher. The existing rule modules and their logic remain intact. |
| Input validation | A single string could be treated as an iterable of characters; invalid items could cause confusing behavior; duplicate and mixed-case entries were not normalized consistently. | Validate the complete input before changing engine state, normalize case/whitespace, ignore empty entries, deduplicate, and reject unknown/non-string values clearly. |
| State isolation | Reusing the engine risked stale facts/results influencing another diagnosis. | Reset working memory and per-run result state for every diagnosis. Invalid batches are rejected before state mutation. |
| Fallback behavior | Empty or unmatched inputs need a deterministic result instead of an unhandled empty result. | Preserve and test the fallback rule for zero selected assertions and unmatched cases. |
| Score semantics | A value called `confidence` could be mistaken for a real-world probability. | Keep the old property for API compatibility, but label it as a heuristic rule-match score and explain that it is not calibrated diagnostic confidence. |
| Safety messaging | A dangerous symptom could fail to produce a warning if the full diagnosis rule did not match. | Add independent safety checks for oil pressure, overheating, brakes, fuel leaks/fumes, exhaust in the cabin, battery/electrical heat, wheel/steering integrity, and an extremely hot catalytic converter. |
| Conflict-resolution inputs | Invalid scores, unknown diagnosis codes, or malformed ranking inputs could produce misleading output. | Add finite/range/type validation and deterministic tie-breaking. |
| CLI behavior | An explicitly empty `--symptoms ""` argument could be confused with an omitted option; invalid inputs and interrupted prompts needed clearer handling. | Distinguish omitted and empty arguments, report invalid assertion names, and handle EOF/keyboard interruption gracefully. |
| User interfaces | Optional UI dependencies and missing/no-result states could lead to confusing startup or display behavior. | Keep core CLI/Tkinter use dependency-free, isolate Streamlit as an optional install, and improve empty-result, safety-warning, and search/display handling. |
| Documentation | Setup instructions, architecture, and score terminology needed to match the implementation. | Update the README, rule documentation, reference list, architecture diagram, and project report. |

## Edge cases tested

- No assertions selected.
- Unknown assertion names.
- A scalar string supplied instead of a collection.
- Non-string items mixed into assertion inputs.
- Empty strings, whitespace, mixed case, and duplicate assertion names.
- Generator/iterable inputs.
- Invalid input batches do not partially modify engine state.
- Repeated diagnosis runs do not leak facts or results from earlier runs.
- Direct assertions do not create duplicates.
- No-match fallback and negated fallback behavior.
- Multiple rules supporting one diagnosis and deterministic ranking.
- Invalid scores (including non-finite and out-of-range values), salience, and unknown diagnosis codes.
- Safety alerts fire independently of diagnosis-rule matches and are deduplicated.
- Empty reports, empty assertion lists, and score-label clarity.
- CLI empty selection, invalid selections, and subprocess smoke execution.
- Runtime rule patterns, salience, and condition counts agree with the CSV rule catalog.

## Verification results

- **299 automated tests passed** with `python -m pytest -q`.
- Python sources compiled successfully with `python -m compileall -q .`.
- CLI smoke checks passed for an ordinary invocation, an empty selection, and an invalid assertion name.
- The updated DOCX project report was rendered to images and visually checked across all nine pages.
- The optional Streamlit module passed Python compilation. The Streamlit server itself was not launched in this environment because Streamlit is not installed; install it using `pip install -r requirements-web.txt` before running that interface.

## Remaining limitations

This is an educational rule-based aid, not a certified vehicle diagnostic system. It does not read OBD-II data, inspect a vehicle, or validate a diagnosis against repair outcomes. Rules require all listed conditions to match, cover common combustion-vehicle faults, and are not calibrated to a specific vehicle model. The heuristic score is useful only for ranking the rule matches represented in this knowledge base. A qualified mechanic and the vehicle service manual remain authoritative; safety warnings should be treated conservatively.
