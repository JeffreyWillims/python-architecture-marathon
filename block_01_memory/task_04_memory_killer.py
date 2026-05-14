# Задача 4: Убийца памяти (Docstrings в проде)

# Условие: Напиши класс GiganticModel с огромным текстом в docstring (в тройных
# кавычках). Создай экземпляр. Задача: Напиши функцию, которая через __doc__
# читает этот текст и выводит его длину. Ответь на вопрос: как запустить этот
# скрипт из терминала так, чтобы __doc__ вернул None и память не тратилась?
# (Подсказка: флаг оптимизации).

from typing import Any


class GiganticModel:
    """
    В реальных системах (FastAPI, Django ORM, Celery) классы могут содержать
    сотни строк документации для автогенерации Swagger/OpenAPI схем.
    Если этот класс инстанцируется миллионы раз или импортируется
    в тысячах воркеров, этот строковый литерал оседает в оперативной памяти.
    """

    pass


def analyze_doc_memory(obj: Any) -> int | None:
    """
    Бизнес-логика: извлекает длину документации.
    Возвращает количество символов, либо None, если память оптимизирована.
    """
    doc_context = getattr(obj, "__doc__", None)

    if doc_context is None:
        return None
    return len(doc_context)


def print_doc_status(obj: Any) -> None:
    """
    UI-слой: рендерит результат в консоль.
    """
    length = analyze_doc_memory(obj)
    if length is None:
        print("Результат: None (Память оптимизирована флагом -OO)")
    else:
        print(f"Длина Docstring: {length} символов (RAM расходуется)")


if __name__ == "__main__":
    model = GiganticModel()
    print_doc_status(model)
