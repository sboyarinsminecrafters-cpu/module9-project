import pytest

from src.decorators import log

# ТЕСТ: Вывод в консоль при успешном выполнении


def test_log_to_console_success(capsys: pytest.CaptureFixture[str]) -> None:
    @log()  # filename не передан
    def add(a: int, b: int) -> int:
        return a + b

    result = add(2, 3)

    # Проверяем, что функция вернула правильный результат
    assert result == 5

    # capsys.readouterr().out перехватывает всё, что было напечатано в консоль
    captured = capsys.readouterr()
    assert captured.out.strip() == "add ok"


# ТЕСТ: Вывод в консоль при ошибке


def test_log_to_console_error(capsys: pytest.CaptureFixture[str]) -> None:
    @log()
    def divide(a: int, b: int) -> float:
        return a / b

    # Проверяем, что функция выбрасывает ошибку ZeroDivisionError
    with pytest.raises(ZeroDivisionError):
        divide(5, 0)

    captured = capsys.readouterr()
    # Проверяем, что в консоль вывелось сообщение об ошибке с нужным форматом
    assert "divide error: division by zero. Inputs: (5, 0), {}" in captured.out


# ТЕСТ 3: Запись в файл при успешном выполнении


def test_log_to_file_success(tmp_path: pytest.TempPathFactory) -> None:
    # tmp_path создает временную директорию, которая удалится после теста
    file_path = tmp_path / "test_log.txt"

    @log(filename=str(file_path))
    def multiply(a: int, b: int) -> int:
        return a * b

    result = multiply(3, 4)
    assert result == 12

    # Открываем файл и проверяем его содержимое
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
        assert content.strip() == "multiply ok"


# ТЕСТ 4: Запись в файл при ошибке


def test_log_to_file_error(tmp_path: pytest.TempPathFactory) -> None:
    file_path = tmp_path / "test_error_log.txt"

    @log(filename=str(file_path))
    def subtract(a: int, b: int) -> int:
        return a - b

    # Специально вызываем ошибку, передав строку вместо числа
    with pytest.raises(TypeError):
        subtract(10, "5")  # type: ignore

    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
        # Проверяем, что в логе записалась ошибка и входные параметры
        assert "subtract error: unsupported operand type(s)" in content
        assert "Inputs: (10, '5'), {}" in content
