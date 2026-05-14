# Задача 11. Memory & Lazy Evaluation (Space Complexity O(1))
# Легенда: Вы тестируете систему, которая обрабатывает гигантские логи (терабайты). Если вы загрузите лог в list, тесты упадут с ошибкой Out Of Memory (OOM).
# Задание:
# Напишите функцию parse_log_lazy(file_path: str) -> Iterator[str]. Она должна читать файл построчно (используя yield).
# Напишите тест (фикстуру), которая создает временный текстовый файл на 100_000 строк (с помощью встроенной фикстуры pytest tmp_path).
# Докажите в тесте с помощью sys.getsizeof(), что память, потребляемая генератором parse_log_lazy, равна O(1)
# (не меняется), независимо от того, 10 строк в файле или 100_000.
import sys
from collections.abc import Iterator
from pathlib import Path
from typing import Callable
import pytest


# ==========================================
# 0. Бизнес-логика (Обычно лежит в отдельном файле)
# ==========================================
def parse_log_lazy(file_path: str) -> Iterator[str]:
    """
    Лениво читает лог-файл построчно.
    Space Complexity O(1).
    """
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            yield line.strip()


# ==========================================
# 1. Архитектура Типов (Type Aliases)
# ==========================================
# Создаем псевдоним типа для нашей функции-фабрики
LogFactory = Callable[[str, int], Path]


# ==========================================
# 2. Фикстуры (Dependency Injection)
# ==========================================
@pytest.fixture
def log_factory(tmp_path: Path) -> Iterator[LogFactory]:
    """
    Паттерн Фабрика. Возвращает функцию для генерации логов.
    """

    def _create_log(name: str, lines_count: int) -> Path:
        log_file: Path = tmp_path / f"{name}.log"
        with log_file.open("w", encoding="utf-8") as f:
            for i in range(lines_count):
                f.write(f"Log entry {i}: Some information about system state\n")
        return log_file

    yield _create_log


# ==========================================
# 3. Тесты
# ==========================================
def test_parse_log_memory_is_constant(log_factory: LogFactory) -> None:
    """
    Доказывает, что размер объекта генератора не зависит от размера файла.
    Space Complexity: O(1).
    """
    # 1. Создаем файлы (БОЛЬШЕ НИКАКИХ # type: ignore)
    small_file: Path = log_factory("small", 10)
    large_file: Path = log_factory("large", 100_000)

    # 2. Инициализируем генераторы
    gen_small: Iterator[str] = parse_log_lazy(str(small_file))
    gen_large: Iterator[str] = parse_log_lazy(str(large_file))

    # 3. Измеряем размер (в байтах) самого объекта генератора
    size_small: int = sys.getsizeof(gen_small)
    size_large: int = sys.getsizeof(gen_large)

    print(f"\nSize of generator (10 lines): {size_small} bytes")
    print(f"Size of generator (100k lines): {size_large} bytes")

    # Проверка инварианта O(1)
    assert size_small == size_large, "Memory footprint must be O(1)"

    # Валидация работы бизнес-логики
    first_entry = next(gen_large)
    assert "Log entry 0" in first_entry
