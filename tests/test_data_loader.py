import pytest
from data_loader import load_csv_data


def test_load_valid_csv(tmp_path):
    """Загрузка одного валидного CSV файла"""
    csv_file = tmp_path / "test.csv"
    csv_file.write_text("title,ctr,retention_rate\nVideo1,20,30")

    result = load_csv_data([str(csv_file)])

    assert len(result) == 1
    assert result[0]["title"] == "Video1"


def test_load_nonexistent_file():
    """Проверка ошибки при указании несуществующего файла"""
    with pytest.raises(FileNotFoundError, match="Файл не найден"):
        load_csv_data(["nonexistent.csv"])


def test_load_multiple_files(tmp_path):
    """Объединение данных из нескольких файлов"""
    file1 = tmp_path / "f1.csv"
    file2 = tmp_path / "f2.csv"

    file1.write_text("title,ctr,retention_rate\nA,10,10")
    file2.write_text("title,ctr,retention_rate\nB,20,20")

    result = load_csv_data([str(file1), str(file2)])

    assert len(result) == 2
    assert result[0]["title"] == "A"
    assert result[1]["title"] == "B"