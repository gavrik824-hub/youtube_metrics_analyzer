import csv
import os
from typing import List, Dict


def load_csv_data(file_paths: List[str]) -> List[Dict[str, str]]:
    """
    Загружает и объединяет данные из нескольких CSV-файлов.

    Args:
        file_paths: Список путей к CSV-файлам.

    Returns:
        Список словарей, где каждый словарь = одна строка из CSV.
        Ключи словаря соответствуют заголовкам колонок.

    Raises:
        FileNotFoundError: Если указанный файл не существует.
        RuntimeError: При ошибках чтения или парсинга CSV.
    """
    combined_data = []

    for path in file_paths:
        if not os.path.exists(path):
            raise FileNotFoundError(f"❌ Файл не найден: '{path}'")

        try:
            # utf-8-sig автоматически убирает BOM, если файл сохранен из Excel
            with open(path, mode="r", encoding="utf-8-sig") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    # Убираем лишние пробелы в заголовках и значениях
                    cleaned_row = {k.strip(): v.strip() for k, v in row.items()}
                    combined_data.append(cleaned_row)

        except Exception as e:
            raise RuntimeError(f"❌ Ошибка чтения файла '{path}': {e}")

    return combined_data
