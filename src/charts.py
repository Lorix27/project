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
    ax.set_xticks(range(2005, 2023, 2))
    ax.set_yscale("log")
    ax.legend()
    save(fig, ax, "by_date.png", "Рост цены акций с января 2005",
         "Год", "Во сколько раз (лог. шкала)")


def bar_by_company(rows):
    groups = {}
    for r in rows:
        groups.setdefault(r["company"], []).append(r["change"])
    items = sorted(((k, sum(v) / len(v)) for k, v in groups.items()), key=lambda i: -i[1])
    fig, ax = plt.subplots()
    ax.bar([i[0] for i in items], [i[1] for i in items])
    ax.set_ylim(bottom=0)
    save(fig, ax, "by_company.png", "Средний рост за месяц по компаниям",
         "Компания", "Изменение, %")


def histogram(rows):
    fig, ax = plt.subplots()
    ax.hist([r["change"] for r in rows], bins=40, edgecolor="white")
    save(fig, ax, "histogram.png", "Распределение месячных изменений",
         "Изменение за месяц, %", "Количество наблюдений")


def scatter_market(rows):
    fig, ax = plt.subplots()
    ax.scatter([r["market_change"] for r in rows], [r["change"] for r in rows], s=10, alpha=0.4)
    save(fig, ax, "scatter.png", "Акции и рынок: изменения за месяц",
         "S&P 500, %", "Акция компании, %")


def make_charts(rows):
    CHARTS.mkdir(exist_ok=True)
    line_by_date(rows)
    bar_by_company(rows)
    histogram(rows)
    scatter_market(rows)
