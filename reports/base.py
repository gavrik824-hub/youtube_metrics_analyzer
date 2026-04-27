from abc import ABC, abstractmethod
from typing import List, Dict, Any


class Report(ABC):
    """
    Абстрактный базовый класс для всех отчетов.
    Позволяет легко добавлять новые отчеты в будущем.
    """

    @abstractmethod
    def generate(self, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Генерирует отчет на основе входных данных.

        Args:
            data: Список словарей с данными из CSV.

        Returns:
            Отфильтрованный и отсортированный список словарей.
        """
        pass

    @abstractmethod
    def get_columns(self) -> List[str]:
        """
        Возвращает список колонок для вывода в таблицу.
        """
        pass