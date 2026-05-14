import pytest
from hypothesis import given, strategies as st
from block_01_memory.task_03_negative_index import MyArray


# ==========================================
#        Тестирование по Оракулу
# ==========================================
@given(
    data=st.lists(st.integers()),  # Списки любой длины
    index=st.integers(),  # Любые индексы
)
def test_myarray_behaves_exactly_like_cpython_list(data: list[int], index: int) -> None:
    """
    Паттерн: Differential Testing.
    Доказываем, что MyArray(data)[index] ведет себя на 100% идентично data[index].
    Hypothesis сгенерирует тысячи краевых случаев (пустые списки, sys.maxsize).
    """

    custom_array = MyArray(data)

    expected_error: type[Exception] | None = None
    expected_value: int | None = None

    # 2. Определяем эталонное поведение Oracle
    try:
        expected_value = data[index]
    except IndexError as e:
        expected_error = type(e)

    # 3. Act & Assert: Сравниваем поведение нашего класса с Оракулом
    if expected_error:
        # Если CPython кидает ошибку, наш класс обязан кинуть ТОЧНО ТАКУЮ ЖЕ
        with pytest.raises(expected_error):
            _ = custom_array[index]
    else:
        # Если CPython отдал значение, наш класс обязан отдать его же
        assert custom_array[index] == expected_value


# ==========================================
# 2. Architecture & Memory Footprint Test
# ==========================================
def test_myarray_memory_optimization_slots() -> None:
    """
    Доказываем, что атрибут __slots__ работает и мы экономим RAM (Space Complexity).
    У объекта не должно быть словаря __dict__, который жрет память.
    """
    obj = MyArray([1, 2, 3])

    # Если разработчик удалит строку __slots__ = ("_data",), этот тест немедленно упадет.
    assert not hasattr(obj, "__dict__"), (
        "Утечка памяти! Нарушен контракт оптимизации __slots__. Объект создал __dict__."
    )
