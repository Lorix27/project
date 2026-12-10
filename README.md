# Акции технологических компаний, 2005–2021

**Автор:** Агибалов Дмитрий Павлович 1 курс группа ММ-4

## Вопрос
Какие из шести технологических компаний росли быстрее всего в 2005–2021 годах,
как менялся рост по годам и чем он отличается от рынка (S&P 500)?

## Данные
`data/source.csv`: 1224 строки (6 компаний × 204 месяца).
Источник: `Stocks.csv` из открытого репозитория
[matplotlib/matplotlib](https://github.com/matplotlib/matplotlib)
(`lib/matplotlib/mpl-data/sample_data/Stocks.csv`), исходные данные Yahoo Finance.
Копия оригинала: `data/raw_stocks.csv`, преобразование: `src/prepare_data.py`.

| Столбец | Значение |
|---|---|
| date | месяц |
| company | компания (категория) |
| price | цена акции за месяц, USD |
| prev_price | цена в предыдущем месяце |
| sp500 | индекс S&P 500 |
| prev_sp500 | индекс в предыдущем месяце |

Программа сама считает изменение за месяц: `(price / prev_price - 1) * 100`.

## Запуск
```bash
pip install -r requirements.txt
python src/analysis.py
```
Результаты печатаются на экран, текстовые ответы записываются в `results/answers.txt`,
графики сохраняются в `charts/`.

## Дашборд
Ссылка: `dashboard/LINK.txt`, скриншот: `dashboard/dashboard.png`.

## Выводы
См. `report.md`.
