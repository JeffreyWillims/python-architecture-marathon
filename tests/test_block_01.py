import pytest
from hypothesis import given, strategies as st
from block_01_memory.task_01_list_allocation import (
    analyze_list_allocation,
    print_memory_report,
    AllocationStep,
)


# ==========================================
# 1. Бизнес-логика: Тестирование инвариантов CPython
# ==========================================
def test_allocation_length_and_basic_types() -> None:
    """
    Проверяет, что генерация истории соответствует запрошенному количеству элементов,
    а возвращаемые типы строго соблюдаются.
    Time Complexity: O(N)
    """
    target = 21
    history = analyze_list_allocation(target)

    assert len(history) == target, "Длина истории должна совпадать с target_elements"
    assert isinstance(history[0], AllocationStep), (
        "Должен возвращаться DTO AllocationStep"
    )
    assert history[0].elements_count == 1, "Первый шаг должен содержать 1 элемент"
    assert not history[0].is_reallocated, (
        "На первом элементе флаг realloc не должен стоять"
    )


def test_monotonic_memory_growth() -> None:
    """
    Тестирование поведения CPython: память списка может только расти
    или оставаться неизменной (ступеньки over-allocation).
    """
    history = analyze_list_allocation(50)

    for i in range(1, len(history)):
        prev_step = history[i - 1]
        current_step = history[i]

        # Инвариант 1: Память никогда не уменьшается при append
        assert current_step.memory_bytes >= prev_step.memory_bytes

        # Инвариант 2: Флаг is_reallocated стоит ТОЛЬКО тогда, когда байты реально выросли
        if current_step.memory_bytes > prev_step.memory_bytes:
            assert current_step.is_reallocated is True
        else:
            assert current_step.is_reallocated is False


# ==========================================
# 2. Edge Cases: Генеративное тестирование (Hypothesis)
# ==========================================
@given(target=st.integers(min_value=0, max_value=1000))
def test_dynamic_allocation_sizes(target: int) -> None:
    """
    Проверка на экстремальных значениях (0 элементов, 1 элемент, 1000 элементов).
    Система не должна падать с IndexError.
    """
    history = analyze_list_allocation(target)
    assert len(history) == target


# ==========================================
# 3. UI Layer: Тестирование вывода в консоль (capsys)
# ==========================================
def test_print_memory_report_format(capsys: pytest.CaptureFixture[str]) -> None:
    """
    Интеграционный тест слоя представления.
    Используем встроенную фикстуру Pytest (capsys) для перехвата вызовов print().
    """
    # Arrange (Подготовка мок-данных, не зависящих от CPython)
    mock_history = [
        AllocationStep(elements_count=1, memory_bytes=56, is_reallocated=False),
        AllocationStep(elements_count=2, memory_bytes=88, is_reallocated=True),
    ]

    # Act (Вызов UI функции)
    print_memory_report(mock_history)

    # Assert (Чтение перехваченного буфера консоли)
    captured = capsys.readouterr()
    stdout = captured.out

    assert "Элементов" in stdout, "Заголовок таблицы отсутствует"
    assert "--> СКАЧОК РАЗМЕРА (realloc)" in stdout, "Флаг скачка памяти не выведен"
    assert "88" in stdout, "Данные о байтах не отрендерились"
