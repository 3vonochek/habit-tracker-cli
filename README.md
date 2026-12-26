# Habit Tracker CLI

## Описание проекта

Habit Tracker CLI — консольная программа на Python
для отслеживания и анализа привычек.

Программа позволяет рассчитывать текущую и максимальную
серию выполнения привычек, процент выполнения недельной
цели и группировать привычки по категориям.

## Возможности программы

- Загрузка данных из JSON-файла.
- Сохранение результатов в JSON.
- Расчёт текущей и максимальной серии.
- Расчёт процента выполнения цели.
- Фильтрация по категориям.
- Фильтрация по частоте выполнения.
- Фильтрация по длине серии.
- Вывод общей статистики.
- Логирование работы программы.

## Установка

Для работы программы необходим Python.

Установка зависимостей:

```bash
python -m pip install -r requirements.txt
```

## Пример входных данных

Файл data/habits.json:

```json
[
    {
        "name": "Зарядка",
        "category": "здоровье",
        "goal_per_week": 5,
        "dates": [
            "2026-12-01",
            "2026-12-02",
            "2026-12-03"
        ]
    }
]
```

## Примеры запуска

Просмотр справки:

```bash
python main.py --help
```

Обработка привычек:

```bash
python main.py -i data/habits.json -o data/output.json --mode process
```

Анализ привычек:

```bash
python main.py -i data/habits.json -o data/output.json --mode analyze
```

Общая статистика:

```bash
python main.py -i data/habits.json -o data/output.json --mode stats
```

Фильтрация по категории:

```bash
python main.py -i data/habits.json -o data/output.json --mode process --category здоровье
```

Запуск с подробным логированием:

```bash
python main.py -i data/habits.json -o data/output.json --mode process --verbose
```

## Аргументы командной строки

| Аргумент | Назначение |
|---|---|
| --input, -i | Путь к входному файлу |
| --output, -o | Путь к выходному файлу |
| --mode | Режим работы программы |
| --category | Фильтрация по категории |
| --min-streak | Минимальная текущая серия |
| --min-per-week | Минимальное количество выполнений за неделю |
| --verbose | Подробное логирование |
| --help | Вывод справки |
| --version | Версия программы |

## Структура проекта

- src/ — исходный код программы.
- tests/ — тесты.
- data/ — входные и выходные данные.
- examples/ — примеры запуска.
- main.py — запуск программы.
- benchmark.py — измерение времени выполнения функций.
- profile_app.py — профилирование программы.
- requirements.txt — зависимости проекта.

## Тестирование

Запуск тестов:

```bash
python -m pytest -v
```

Проверка покрытия:

```bash
python -m pytest --cov=src --cov-report=term-missing
```

Результаты тестирования:

- Всего тестов: 16.
- Успешно пройдено: 16.
- Ошибок: 0.
- Покрытие исходного кода src: 78%.

## Профилирование

Профилирование через cProfile:

```bash
python profile_app.py
```

Измерение времени через timeit:

```bash
python benchmark.py
```

После оптимизации количество вызовов функций
уменьшилось с 916 до 855, примерно на 6,66%.

## Логирование

Журнал работы программы сохраняется в data/app.log.

Поддерживаются уровни DEBUG, INFO, WARNING и ERROR.

## Используемые технологии

- Python
- argparse
- pathlib
- logging
- functools
- pytest
- pytest-cov
- cProfile
- timeit

## Версия проекта

1.0.0

## Автор

ФИО: Трошев Никита Антонович

Группа: ИТ-4

Репозиторий: https://github.com/3vonochek/habit-tracker-cli.git

## Лицензия

MIT