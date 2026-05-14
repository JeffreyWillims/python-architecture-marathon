import subprocess
import sys
from pathlib import Path

# Вычисляем абсолютный путь к тестируемому скрипту
TARGET_SCRIPT = Path(__file__).parent.parent / "block_01_memory" / "task_04_memory_killer.py"


def test_docstring_exists_in_normal_mode() -> None:
    """
    Интеграционный тест: Запуск скрипта в обычном режиме.
    Убеждаемся, что докстринг загружается в память.
    """
    # Вызываем: python task_04_memory_killer.py
    result = subprocess.run(
        [sys.executable, str(TARGET_SCRIPT)],
        capture_output=True,
        text=True,
        check=True
    )

    stdout = result.stdout
    assert "Длина Docstring:" in stdout, "Докстринг должен присутствовать в памяти"
    assert "RAM расходуется" in stdout


def test_docstring_stripped_in_optimized_mode() -> None:
    """
    Интеграционный тест: Запуск скрипта с флагом -OO.
    Убеждаемся, что интерпретатор физически вырезал __doc__ из памяти.
    """
    # Вызываем: python -OO task_04_memory_killer.py
    result = subprocess.run(
        [sys.executable, "-OO", str(TARGET_SCRIPT)],
        capture_output=True,
        text=True,
        check=True
    )

    stdout = result.stdout
    assert "Результат: None" in stdout, "Флаг -OO не сработал"
    assert "Память оптимизирована" in stdout