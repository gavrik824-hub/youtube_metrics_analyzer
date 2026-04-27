import pytest
from reports.clickbait import ClickbaitReport


@pytest.fixture
def sample_data():
    """Тестовые данные с разными комбинациями CTR и удержания"""
    return [
        {"title": "Clickbait 1", "ctr": "25", "retention_rate": "20"},
        {"title": "Clickbait 2", "ctr": "18", "retention_rate": "30"},
        {"title": "Normal", "ctr": "10", "retention_rate": "50"},
        {"title": "High Retention", "ctr": "20", "retention_rate": "60"},
    ]


def test_clickbait_filter(sample_data):
    """Проверяем, что остаются только видео с ctr > 15 и retention < 40"""
    report = ClickbaitReport()
    result = report.generate(sample_data)

    assert len(result) == 2
    assert result[0]["title"] == "Clickbait 1"
    assert result[1]["title"] == "Clickbait 2"


def test_clickbait_sorting_descending_ctr():
    """Проверяем сортировку по убыванию CTR"""
    data = [
        {"title": "A", "ctr": "20", "retention_rate": "10"},
        {"title": "B", "ctr": "25", "retention_rate": "10"},
        {"title": "C", "ctr": "16", "retention_rate": "10"},
    ]
    report = ClickbaitReport()
    result = report.generate(data)

    # Извлекаем CTR для проверки порядка
    ctrs = [float(row["ctr"]) for row in result]
    assert ctrs == [25.0, 20.0, 16.0], "CTR должны идти по убыванию"


def test_clickbait_empty_result():
    """Проверяем поведение, когда нет подходящих видео"""
    data = [
        {"title": "A", "ctr": "10", "retention_rate": "50"},
        {"title": "B", "ctr": "5", "retention_rate": "80"},
    ]
    report = ClickbaitReport()
    result = report.generate(data)

    assert result == []