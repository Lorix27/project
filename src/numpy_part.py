"""Блок NumPy: массивы строятся из строк CSV."""
import numpy as np


def run_numpy(rows):
    values = np.array([r["change"] for r in rows])
    print("\n--- NumPy ---")
    print("shape:", values.shape)
    print(f"среднее: {values.mean():.2f}, максимум: {values.max():.2f}")

    above_average = values[values > values.mean()]
    print("значений выше среднего:", len(above_average))

    table = np.array([[r["price"], r["prev_price"]] for r in rows])
    print("форма таблицы:", table.shape)
    print("первые 3 строки (price, prev_price):")
    print(table[:3, :2])
