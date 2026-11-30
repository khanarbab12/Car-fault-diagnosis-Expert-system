"""Console interface: pick subsystems, answer y/n/q questions, get a diagnosis with explanation."""

from typing import Callable, List, Optional

from engine.expert_engine import CarFaultExpertEngine
from explanation.explainer import format_result
from interface.questions import get_question
from knowledge_base.facts import ASSERTIONS, CATEGORY_LABELS

YES = {"y", "yes"}
NO = {"n", "no"}
QUIT = {"q", "quit", "exit"}


def _read(input_fn: Callable[[str], str], prompt: str) -> str:
    try:
        return input_fn(prompt).strip().lower()
    except (EOFError, KeyboardInterrupt):
        return "q"


def choose_categories(input_fn=input, output_fn=print) -> List[str]:
    """Ask which subsystems to check. Returns a list of category keys (empty means quit)."""
    keys = list(ASSERTIONS)
    output_fn("\nWhich part of the car has the problem?")
    for number, key in enumerate(keys, start=1):
        output_fn(f"  {number:>2}. {CATEGORY_LABELS[key]}")
    output_fn("  all. Check every subsystem (300 questions)")
    output_fn("  q. Quit")
    while True:
        answer = _read(input_fn, "Enter numbers separated by commas (for example 1,3) or 'all': ")
        if answer in QUIT:
            return []
        if answer in ("all", "a"):
            return keys
        try:
            parts = [part.strip() for part in answer.split(",")]
            if not parts or any(not part for part in parts):
                raise ValueError("empty menu item")
            numbers = [int(part) for part in parts]
        except ValueError:
            numbers = []
        if numbers and all(1 <= n <= len(keys) for n in numbers):
            return [keys[n - 1] for n in dict.fromkeys(numbers)]
        output_fn("Please enter valid numbers from the list, 'all', or 'q'.")


def ask_questions(categories: List[str], input_fn=input, output_fn=print):
    """Ask the yes/no questions. Returns (list of 'yes' assertions, quit_early flag)."""
    yes_answers: List[str] = []
    unknown = [category for category in categories if category not in ASSERTIONS]
    if unknown:
        raise ValueError("Unknown subsystem(s): " + ", ".join(map(str, unknown)))
    output_fn("\nAnswer with y (yes), n (no) or q (stop asking and diagnose now).")
    for category in dict.fromkeys(categories):
        values = ASSERTIONS[category]
        output_fn(f"\n--- {CATEGORY_LABELS[category]} ---")
        for index, value in enumerate(values, start=1):
            question = get_question(value)
            while True:
                answer = _read(input_fn, f"[{index}/{len(values)}] {question} (y/n/q): ")
                if answer in YES:
                    yes_answers.append(value)
                    break
                if answer in NO:
                    break
                if answer in QUIT:
                    return yes_answers, True
                output_fn("Please answer y, n or q.")
    return yes_answers, False


def run_cli(input_fn=input, output_fn=print, engine: Optional[CarFaultExpertEngine] = None):
    """Run the interactive loop. Returns the ranked diagnoses of the last run (or None)."""
    engine = engine if engine is not None else CarFaultExpertEngine()
    output_fn("=" * 64)
    output_fn(" CAR FAULT DIAGNOSIS EXPERT SYSTEM")
    output_fn(" 100 rules over 300 symptoms and observations, 10 car subsystems")
    output_fn("=" * 64)
    ranked = None
    while True:
        categories = choose_categories(input_fn, output_fn)
        if not categories:
            output_fn("Goodbye.")
            return ranked
        symptoms, stopped_early = ask_questions(categories, input_fn, output_fn)
        if stopped_early:
            output_fn("\nQuestion flow stopped early; diagnosing only the answers confirmed so far.")
        output_fn(f"\nYou confirmed {len(symptoms)} symptom(s)/observation(s). Running inference...\n")
        ranked = engine.run_diagnosis(symptoms)
        output_fn(format_result(ranked, engine.fired_rules, assertions=symptoms))
        again = _read(input_fn, "\nDiagnose another problem? (y/n): ")
        if again not in YES:
            output_fn("Goodbye.")
            return ranked
