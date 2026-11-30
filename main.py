"""Entry point: ``python main.py`` (console), ``python main.py --gui`` (Tkinter window),
or ``python main.py --symptoms eng_cranks_no_start,bat_clicking_no_crank`` (one-shot, no questions).
"""

import argparse
import sys

from engine.expert_engine import CarFaultExpertEngine
from explanation.explainer import format_result
from interface.cli import run_cli


def build_parser():
    parser = argparse.ArgumentParser(description="Car fault diagnosis expert system (100 rules, 300 assertions).")
    parser.add_argument("--gui", action="store_true", help="open the Tkinter graphical interface")
    parser.add_argument(
        "--symptoms",
        metavar="LIST",
        help="comma-separated assertion names; diagnose them directly without asking questions",
    )
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)

    if args.symptoms is not None:
        names = [part.strip() for part in args.symptoms.split(",")]
        names = [name for name in names if name]
        expert = CarFaultExpertEngine()
        try:
            ranked = expert.run_diagnosis(names)
        except (TypeError, ValueError) as error:
            print(f"Input error: {error}")
            print("See data/assertion_catalog.csv for valid assertion names.")
            return 2
        print(format_result(ranked, expert.fired_rules, assertions=expert.asserted))
        return 0

    if args.gui:
        from interface.gui import launch_gui

        if launch_gui():
            return 0
        print("Falling back to the console interface.\n")

    run_cli()
    return 0


if __name__ == "__main__":
    sys.exit(main())
