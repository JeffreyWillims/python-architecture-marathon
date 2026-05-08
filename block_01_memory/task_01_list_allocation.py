# Задача 1: Анализ Over-allocation (List)

# Условие: Напиши скрипт, который показывает, как Python выделяет лишнюю память
# для списков при append. Задача: Создай пустой список data =[]. В цикле от 0
# до 20 добавляй в него элементы. На каждой итерации выводи длину списка
# len(data) и его физический размер в байтах sys.getsizeof(data). Ожидаемый
# результат (наблюдение): Ты увидишь, что размер в байтах растет не на
# каждой итерации, а "ступеньками".

import sys
from typing import NamedTuple


class AllocationStep(NamedTuple):
    """
    DTO (Data Transfer Object) для хранения состояния списка на конкретном шаге.
    """

    elements_count: int
    memory_bytes: int
    is_reallocated: bool


def analyze_list_allocation(target_elements: int = 21) -> list[AllocationStep]:
    """
    Бизнес-логика: анализирует over-allocation CPython списка.
    Возвращает строгий массив состояний памяти без побочных эффектов (print).
    """
    # Исправление ошибки Mypy: строго указываем тип пустого списка
    data: list[int] = []
    history: list[AllocationStep] = []

    prev_size: int = 0

    for i in range(target_elements):
        data.append(i)
        current_size: int = sys.getsizeof(data)

        # Если размер изменился (и это не первый элемент) - произошел realloc
        is_realloc: bool = current_size > prev_size and i > 0

        step = AllocationStep(
            elements_count=len(data),
            memory_bytes=current_size,
            is_reallocated=is_realloc,
        )
        history.append(step)

        prev_size = current_size

    return history


def print_memory_report(history: list[AllocationStep]) -> None:
    """
    UI-слой: отвечает исключительно за красивый вывод данных в консоль.
    """
    print(f"{'Элементов':<10} | {'Размер (байты)':<15} | {'Наблюдение'}")
    print("-" * 55)

    for step in history:
        observation = "--> СКАЧОК РАЗМЕРА (realloc)" if step.is_reallocated else ""
        print(f"{step.elements_count:<10} | {step.memory_bytes:<15} | {observation}")


if __name__ == "__main__":
    # Запускаем скрипт, только если файл вызван напрямую
    steps_data = analyze_list_allocation(21)
    print_memory_report(steps_data)
