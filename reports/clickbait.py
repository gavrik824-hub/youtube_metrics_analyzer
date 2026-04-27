from typing import List, Dict, Any
from .base import Report


class ClickbaitReport(Report):
    """
    Отчет по кликбейтным видео.

    Критерии:
    - ctr > 15 (высокая кликабельность)
    - retention_rate < 40 (низкое удержание)

    Сортировка: по убыванию ctr
    """

    def generate(self, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        filtered = []

        for row in data:
            try:
                ctr = float(row['ctr'])
                retention = float(row['retention_rate'])
            except (ValueError, KeyError):
                # Пропускаем строки с некорректными данными
                continue

            if ctr > 15 and retention < 40:
                filtered.append(row)

        # Сортируем по убыванию ctr
        return sorted(filtered, key=lambda x: float(x['ctr']), reverse=True)

    def get_columns(self) -> List[str]:
        return ['title', 'ctr', 'retention_rate']