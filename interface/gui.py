"""Tkinter GUI: tick the symptoms and observations, press Diagnose, read the result.

``launch_gui()`` returns False (without raising) when Tkinter or a display is not available,
so ``main.py`` can fall back to the console interface.
"""

from engine.expert_engine import CarFaultExpertEngine
from explanation.explainer import format_result
from interface.questions import get_question
from knowledge_base.facts import ASSERTION_KIND, ASSERTIONS, CATEGORY_LABELS


def launch_gui(engine=None) -> bool:
    """Open the main window. Returns True after the window closes, False if the GUI is unavailable."""
    try:
        import tkinter as tk
        from tkinter import ttk
        from tkinter.scrolledtext import ScrolledText
    except ImportError:
        print("Tkinter is not installed in this Python, so the GUI is unavailable.")
        return False

    try:
        root = tk.Tk()
    except tk.TclError as error:  # no display (for example a headless server)
        print(f"Could not open a window ({error}).")
        return False

    engine = engine if engine is not None else CarFaultExpertEngine()
    root.title("Car Fault Diagnosis Expert System")
    root.geometry("1180x720")

    variables = {}  # assertion value -> tk.BooleanVar

    left = ttk.Frame(root, padding=6)
    left.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    right = ttk.Frame(root, padding=6)
    right.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

    ttk.Label(left, text="Tick everything that applies to your car:", font=("Segoe UI", 11, "bold")).pack(anchor="w")
    notebook = ttk.Notebook(left)
    notebook.pack(fill=tk.BOTH, expand=True, pady=4)

    for category, values in ASSERTIONS.items():
        tab = ttk.Frame(notebook)
        notebook.add(tab, text=CATEGORY_LABELS[category])
        canvas = tk.Canvas(tab, highlightthickness=0)
        scrollbar = ttk.Scrollbar(tab, orient="vertical", command=canvas.yview)
        inner = ttk.Frame(canvas)
        inner.bind("<Configure>", lambda e, c=canvas: c.configure(scrollregion=c.bbox("all")))
        canvas.create_window((0, 0), window=inner, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        for value in values:
            var = tk.BooleanVar(value=False)
            variables[value] = var
            tag = "Symptom" if ASSERTION_KIND[value] == "symptom" else "Check"
            ttk.Checkbutton(inner, text=f"[{tag}] {get_question(value)}", variable=var).pack(
                anchor="w", padx=6, pady=1
            )

    ttk.Label(right, text="Diagnosis and explanation:", font=("Segoe UI", 11, "bold")).pack(anchor="w")
    output = ScrolledText(right, wrap=tk.WORD, font=("Consolas", 10))
    output.pack(fill=tk.BOTH, expand=True, pady=4)
    output.insert(tk.END, "Select symptoms on the left, then press 'Diagnose'.")
    output.configure(state=tk.DISABLED)

    status = tk.StringVar(value="0 selected")

    def update_status(*_):
        status.set(f"{sum(v.get() for v in variables.values())} selected")

    for var in variables.values():
        var.trace_add("write", update_status)

    def show(text):
        output.configure(state=tk.NORMAL)
        output.delete("1.0", tk.END)
        output.insert(tk.END, text)
        output.configure(state=tk.DISABLED)

    def diagnose():
        chosen = [value for value, var in variables.items() if var.get()]
        ranked = engine.run_diagnosis(chosen)
        header = f"Selected {len(chosen)} item(s).\n\n"
        show(header + format_result(ranked, engine.fired_rules, assertions=chosen))

    def clear():
        for var in variables.values():
            var.set(False)
        show("Selection cleared. Select symptoms on the left, then press 'Diagnose'.")

    buttons = ttk.Frame(left)
    buttons.pack(fill=tk.X)
    ttk.Button(buttons, text="Diagnose", command=diagnose).pack(side=tk.LEFT, padx=4)
    ttk.Button(buttons, text="Clear all", command=clear).pack(side=tk.LEFT, padx=4)
    ttk.Button(buttons, text="Quit", command=root.destroy).pack(side=tk.LEFT, padx=4)
    ttk.Label(buttons, textvariable=status).pack(side=tk.RIGHT, padx=8)

    root.mainloop()
    return True
