"""Чтение data/source.csv стандартным модулем csv."""
import csv
from pathlib import Path

SOURCE = Path(__file__).resolve().parent.parent / "data" / "source.csv"
NUMERIC = ("price", "prev_price", "sp500", "prev_sp500")


def load_rows(path=SOURCE):
    """Возвращает список словарей; числовые поля переведены в float."""
    rows = []
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            for key in NUMERIC:
                row[key] = float(row[key])
            rows.append(row)
    return rows
