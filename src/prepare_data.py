"""Готовит data/source.csv из исходного data/raw_stocks.csv.

Берём месячные строки (1-е число) за 2005-2021 годы и переводим таблицу
из «широкого» вида (столбец на компанию) в «длинный» (строка на компанию).
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
COMPANIES = {"AAPL": "Apple", "ADBE": "Adobe", "AMZN": "Amazon",
             "GOOGL": "Google", "IBM": "IBM", "MSFT": "Microsoft"}


def main():
    with open(DATA / "raw_stocks.csv", encoding="utf-8") as f:
        lines = [line for line in f if not line.startswith("#")]
    months = [r for r in csv.DictReader(lines) if r["Date"].endswith("-01")]

    result = []
    for prev, cur in zip(months, months[1:]):
        if not "2005" <= cur["Date"][:4] <= "2021":
            continue
        for ticker, name in COMPANIES.items():
            result.append([cur["Date"], name,
                           round(float(cur[ticker]), 4), round(float(prev[ticker]), 4),
                           round(float(cur["^GSPC"]), 2), round(float(prev["^GSPC"]), 2)])

    with open(DATA / "source.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["date", "company", "price", "prev_price", "sp500", "prev_sp500"])
        writer.writerows(result)
    print("Записано строк:", len(result))


if __name__ == "__main__":
    main()
