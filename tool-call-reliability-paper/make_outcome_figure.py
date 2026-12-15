"""Figure 3: tasks right in all five attempts, in some, or in none (values of Table 2).

  python tool-call-reliability-paper/make_outcome_figure.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
BLUE, YELLOW, RED, GREEN = "#1f5fbf", "#e3a800", "#d62728", "#5fa65a"
plt.rcParams.update({"font.size": 8.5, "axes.spines.top": False, "axes.spines.right": False})
ROWS = [("llama3.1:8b, English, wording", 7, 1, 0), ("llama3.1:8b, English, sampling", 7, 1, 0),
        ("llama3.1:8b, Roman Urdu, wording", 3, 5, 0), ("llama3.1:8b, Roman Urdu, sampling", 3, 1, 4),
        ("qwen2.5:3b, English, wording", 6, 2, 0), ("qwen2.5:3b, English, sampling", 6, 1, 1),
        ("qwen2.5:3b, Roman Urdu, wording", 1, 7, 0), ("qwen2.5:3b, Roman Urdu, sampling", 2, 3, 3)]


def main():
    fig, ax = plt.subplots(figsize=(7.0, 3.0), dpi=200)
    for i, (lab, a, s, n) in enumerate(ROWS):
        ax.barh(i, a, color=GREEN, label="right in all 5" if i == 0 else None)
        ax.barh(i, s, left=a, color=YELLOW, label="right in some" if i == 0 else None)
        ax.barh(i, n, left=a + s, color=RED, label="right in none" if i == 0 else None)
        for x0, v in ((0, a), (a, s), (a + s, n)):
            if v:
                ax.text(x0 + v / 2, i, str(v), ha="center", va="center", fontsize=7.5,
                        color="white" if x0 == a + s and v else "black")
    ax.set_yticks(range(len(ROWS)), [r[0] for r in ROWS], fontsize=7.5); ax.invert_yaxis()
    ax.set_xlabel("tasks (of 8)"); ax.set_xlim(0, 8)
    ax.legend(ncol=3, fontsize=7.5, frameon=False, loc="lower center", bbox_to_anchor=(0.4, 1.0))
    fig.tight_layout()
    fig.savefig(HERE / "figures" / "fig_outcomes.png"); fig.savefig(HERE / "figures" / "fig_outcomes.pdf")
    print("wrote fig_outcomes")


if __name__ == "__main__":
    main()
