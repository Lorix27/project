"""Четыре графика Matplotlib в папке charts/."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

CHARTS = Path(__file__).resolve().parent.parent / "charts"


def save(fig, ax, name, title, xlabel, ylabel):
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    fig.savefig(CHARTS / name, dpi=160, bbox_inches="tight")
    plt.close(fig)


def line_by_date(rows):
    fig, ax = plt.subplots(figsize=(10, 5))
    for company in sorted({r["company"] for r in rows}):
        group = sorted((r for r in rows if r["company"] == company), key=lambda r: r["date"])
        years = [int(r["date"][:4]) + (int(r["date"][5:7]) - 1) / 12 for r in group]
        ax.plot(years, [r["price"] / group[0]["price"] for r in group], label=company)
    ax.set_yscale("log")
    ax.legend()
    save(fig, ax, "by_date.png", "Рост цены акций с января 2005",
         "Год", "Во сколько раз (лог. шкала)")
