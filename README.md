# YouTube Video Metrics Analyzer

CLI-приложение для анализа метрик YouTube-видео и формирования отчётов.

## Установка

```bash
pip install -r requirements.txt
```

## Использование

```bash
python main.py --files examples/stats1.csv examples/stats2.csv --report clickbait
```
Параметры:
- --files — пути к CSV-файлам (можно несколько)
- --report — название отчёта (clickbait)

## Отчёт clickbait

Анализ и фильтрация метрик видео по заданным критериям:
- CTR > 15% (высокая кликабельность)
- Retention Rate < 40% (низкое удержание)

## Архитектура

Код разделён на логические блоки для удобства поддержки:

```
workemate_task/
├── data_loader.py      # чтение и валидация CVS
├── main.py             # принимает аргументы, выводит таблицу
├── pytest.ini          # конфигурация pytest
├── requirements.txt    # зависимости проекта
├── README.md           # документация
├── examples/           # тестовые данные и скриншоты
│ ├── stats1.csv
│ ├── stats2.csv
│ └── screenshot.png
├── reports/            # модуль отчётов
│ ├── init.py
│ ├── base.py           # родительский класс для отчётов
│ └── clickbait.py      # реализация отчёта clickbait
└── tests/              # Модуль тесты
├── test_data_loader.py
└── test_reports.py
```

## Тестирование

```bash
pytest
```

Что проверяют тесты: загрузка CSV, фильтрация, сортировка, обработка ошибок.

## Пример вывода

<img src="examples/screenshot.png" alt="Консольный вывод" width="600">

## Требования

- Python 3.8+
- tabulate>=0.9.0
- pytest>=7.0.0

## Автор

Гаврил Уляшов  
Junior Python Developer  
[GitHub](https://github.com/gavrik824-hub) | [Telegram](https://t.me/angrymushroom86)
