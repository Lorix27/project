"""Главная программа: python src/analysis.py"""
from pathlib import Path

from charts import make_charts
from load_data import load_rows
from numpy_part import run_numpy

ROOT = Path(__file__).resolve().parent.parent


def change_percent(current, previous):
    """Изменение за месяц в процентах (в CSV такого столбца нет)."""
    return (current / previous - 1) * 100


def add_changes(rows):
    for row in rows:
        row["change"] = change_percent(row["price"], row["prev_price"])
        row["market_change"] = change_percent(row["sp500"], row["prev_sp500"])
    return rows


def mean(values):
    return sum(values) / len(values)


def group_values(rows, key, field):
    """Словарь: значение ключа -> список чисел из поля field."""
    groups = {}
    for row in rows:
        groups.setdefault(key(row), []).append(row[field])
    return groups


def mean_by(rows, key, field):
    return {name: mean(vals) for name, vals in group_values(rows, key, field).items()}


def by_company(row):
    return row["company"]


def by_year(row):
    return row["date"][:4]


def best(result):
    """Пара (название, значение) с самым большим значением."""
    return max(result.items(), key=lambda item: item[1])


def growth_times(rows):
    """Во сколько раз выросла цена: последняя / первая по каждой компании."""
    ordered = sorted(rows, key=lambda r: r["date"])
    prices = group_values(ordered, by_company, "price")
    return {name: p[-1] / p[0] for name, p in prices.items()}


def build_answers(rows):
    avg_change = mean_by(rows, by_company, "change")
    years = mean_by(rows, by_year, "change")
    growth = growth_times(rows)
    leader, leader_value = best(avg_change)
    best_year, best_year_value = best(years)
    worst_year, worst_value = min(years.items(), key=lambda item: item[1])

    lines = [
        f"Строк в файле: {len(rows)}",
        f"Средняя цена акции: {mean([r['price'] for r in rows]):.2f} USD",
        f"Среднее изменение за месяц: {mean([r['change'] for r in rows]):.2f} %",
        f"Лидер по среднему росту за месяц: {leader} ({leader_value:.2f} %)",
        "",
        "Средний месячный рост по компаниям:",
    ]
    for name, value in sorted(avg_change.items(), key=lambda i: -i[1]):
        lines.append(f"  {name}: {value:.2f} % (цена выросла в {growth[name]:.1f} раза)")
    lines += ["", "Средний месячный рост по годам:"]
    lines += [f"  {year}: {value:+.2f} %" for year, value in sorted(years.items())]
    lines += [
        f"Лучший год: {best_year} ({best_year_value:+.2f} %)",
        f"Худший год: {worst_year} ({worst_value:+.2f} %)",
        "",
        "Сравнение Apple и IBM:",
    ]
    for name in ("Apple", "IBM"):
        group = [r for r in rows if r["company"] == name]
        up = sum(1 for r in group if r["change"] > 0)
        lines.append(f"  {name}: рост {avg_change[name]:.2f} % в месяц, "
                     f"растущих месяцев {up} из {len(group)}")
    beat = sum(1 for r in rows if r["change"] > r["market_change"])
    market = mean([r["market_change"] for r in rows])
    lines += [
        "",
        f"Средний месячный рост S&P 500: {market:.2f} %",
        f"Доля случаев, когда акция обогнала S&P 500: {beat / len(rows) * 100:.1f} %",
    ]
    return "\n".join(lines)


def main():
    rows = add_changes(load_rows())
    text = build_answers(rows)
    print(text)
    out = ROOT / "results" / "answers.txt"
    out.parent.mkdir(exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    run_numpy(rows)
    make_charts(rows)
    return rows


if __name__ == "__main__":
    main()
