import argparse
import sys
from tabulate import tabulate

from data_loader import load_csv_data
from reports.clickbait import ClickbaitReport


def main():
    # 1. Настройка CLI
    parser = argparse.ArgumentParser(description="CLI для анализа метрик YouTube-видео")
    parser.add_argument("--files", nargs="+", required=True, help="Пути к CSV-файлам с данными")
    parser.add_argument("--report", required=True, help="Название отчета (например: clickbait)")
    args = parser.parse_args()

    # 2. Загрузка данных с обработкой ошибок
    try:
        data = load_csv_data(args.files)
    except Exception as e:
        print(f"❌ Ошибка загрузки данных: {e}", file=sys.stderr)
        sys.exit(1)

    # 3. Реестр отчетов (архитектура для масштабирования)
    reports_registry = {
        "clickbait": ClickbaitReport,
    }

    if args.report not in reports_registry:
        print(f"❌ Неизвестный отчет: '{args.report}'. Доступные: {', '.join(reports_registry.keys())}", file=sys.stderr)
        sys.exit(1)

    # 4. Генерация отчета
    report_class = reports_registry[args.report]
    report_instance = report_class()
    result = report_instance.generate(data)

    if not result:
        print("ℹ️ Нет видео, соответствующих критериям отчета.")
        sys.exit(0)

    # 5. Форматирование и вывод в консоль
    columns = report_instance.get_columns()
    table_rows = [[row[col] for col in columns] for row in result]

    # tablefmt="grid" дает четкие границы, как в примере задания
    print(tabulate(table_rows, headers=columns, tablefmt="grid"))


if __name__ == "__main__":
    main()