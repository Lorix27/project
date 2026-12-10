# Сборка дашборда в DataLens

1. datalens.yandex.cloud → Создать подключение → Файлы → загрузить `data/source.csv`.
2. Создать датасет. Типы: date — Дата, company — Строка, остальные — Дробное число.
3. Добавить вычисляемые поля:
   - `year`: `YEAR([date])`
   - `change`: `([price] / [prev_price] - 1) * 100` (агрегация: нет)
   - `direction`: `IF [price] > [prev_price] THEN "Рост" ELSE "Падение" END`
4. Создать чарты:
   - Столбчатая: X = company, Y = change (среднее).
   - Линейный: X = date, Y = price (среднее), цвета = company. Для оси Y включить логарифмическую шкалу.
   - Круговая: цвета = direction, показатель = date (количество).
   - Таблица: company, price (среднее), price (максимум), change (среднее), date (количество).
5. Новый дашборд: добавить 4 чарта и 2 селектора (company и year) на основе датасета.
6. Сохранить, открыть доступ по публичной ссылке (проверить в режиме инкогнито).
7. Ссылку вставить в `LINK.txt`, скриншот сохранить как `dashboard.png`.

Проверка: без фильтров средний change у Apple должен быть около 3,01.

Затем:
    git add dashboard
    git commit -m "create datalens dashboard"
