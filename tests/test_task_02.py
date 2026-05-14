# python 3.12+
from functools import partial

from block_01_memory.task_02_late_binding import (
    generate_callbacks_bad,
    generate_callbacks_good_default,
    generate_callbacks_good_partial,
)


def test_late_binding_bug_reproduced() -> None:
    """
    Доказываем наличие бага: все коллбэки вернут 'Worker 2',
    так как цикл range(3) остановится на i=2.
    """
    callbacks = generate_callbacks_bad(3)
    results = [func() for func in callbacks]

    assert results == ["Worker 2", "Worker 2", "Worker 2"], (
        "Баг Late Binding не воспроизвелся!"
    )

    # 🔬 ИНТРОСПЕКЦИЯ ПАМЯТИ (Type Guarding для Mypy)
    closure = callbacks[0].__closure__
    assert closure is not None, "Архитектурная гарантия: замыкание должно существовать"

    closure_cell = closure[0]
    # Ячейка памяти ссылается на последнее значение цикла (2)
    assert closure_cell.cell_contents == 2


def test_early_binding_with_defaults() -> None:
    """
    Доказываем, что фиксация через default argument работает.
    """
    callbacks = generate_callbacks_good_default(3)
    results = [func() for func in callbacks]

    assert results == ["Worker 0", "Worker 1", "Worker 2"]

    # 🔬 ИНТРОСПЕКЦИЯ ПАМЯТИ
    # Замыканий здесь нет (None)
    assert callbacks[0].__closure__ is None

    # Type Guard для __defaults__
    defaults = callbacks[0].__defaults__
    assert defaults is not None, "Ожидаем наличие дефолтных аргументов"
    assert defaults == (0,)


def test_early_binding_with_partial() -> None:
    """
    Доказываем работу Enterprise-стандарта (functools.partial).
    """
    callbacks = generate_callbacks_good_partial(3)
    results = [func() for func in callbacks]

    assert results == ["Worker 0", "Worker 1", "Worker 2"]

    cb_0 = callbacks[0]
    cb_2 = callbacks[2]

    # Инженерия типов (Type Narrowing)
    # Мы доказываем Mypy, что под абстракцией Callable лежит объект partial
    assert isinstance(cb_0, partial), "Объект должен быть инстансом functools.partial"
    assert isinstance(cb_2, partial), "Объект должен быть инстансом functools.partial"

    # Теперь Mypy знает, что атрибут .args точно существует
    assert cb_0.args == (0,)
    assert cb_2.args == (2,)
