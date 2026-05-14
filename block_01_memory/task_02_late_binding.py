# Задача 2: Опасность Лямбда-замыканий (Late Binding)
# Условие: Джун написал код генерации функций, но все они возвращают одно и то же
# число. Найди баг и исправь его, объяснив концепцию позднего связывания (Late
# Binding). Входной код:
# def create_multipliers():
#    return [lambda x: x * i for i in range(3)]
# multipliers = create_multipliers()
# Ожидание: multipliers[0](2) -> 0, multipliers[1](2) -> 2
# Факт: multipliers[0](2) -> 4, multipliers[1](2) -> 4

from typing import Callable
from functools import partial

# Строгий контракт: функция без аргументов, возвращающая строку
WorkerCallback = Callable[[], str]


def generate_callbacks_bad(count: int = 5) -> list[WorkerCallback]:
    """
    [ANTI-PATTERN] Демонстрация бага Late Binding.
    Лямбда захватывает ССЫЛКУ на переменную `i`, а не её значение.
    """
    return [lambda: f"Worker {i}" for i in range(count)]


def generate_callbacks_good_default(count: int = 5) -> list[WorkerCallback]:
    """
    [SOLUTION 1] Early Binding через аргументы по умолчанию.
    Значение `i` копируется в кортеж __defaults__ функции при её создании.
    """
    # Архитектурное примечание: lambda i=i нарушает контракт Callable[[], str],
    # так как добавляет аргумент. Мы подавляем Mypy через type: ignore,
    # признавая этот метод осознанным "грязным хаком".
    return [
        lambda i=i: f"Worker {i}"  # type: ignore[misc]
        for i in range(count)
    ]


def generate_callbacks_good_partial(count: int = 5) -> list[WorkerCallback]:
    """
    [SOLUTION 2 - ENTERPRISE STANDARD] Использование functools.partial.
    Создает замороженный объект-обертку на уровне C-API, фиксируя аргументы.
    Гарантирует 100% изоляцию состояния и строгую типизацию.
    """

    def _worker_logic(worker_id: int) -> str:
        return f"Worker {worker_id}"

    return [partial(_worker_logic, i) for i in range(count)]
