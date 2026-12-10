import functools
from typing import Any, Callable


def log(filename: str | None = None) -> Callable:
    """
    Декоратор для логирования выполнения функции.
    Если передан filename, логи пишутся в файл, иначе выводятся в консоль.
    """

    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            try:
                result = func(*args, **kwargs)

                log_message = f"{func.__name__} ok"

                # 3. Записываем в файл или консоль
                if filename:
                    with open(filename, "a", encoding="utf-8") as f:
                        f.write(log_message + "\n")
                else:
                    print(log_message)

                return result

            except Exception as e:
                log_message = f"{func.__name__} error: {e}. Inputs: {args}, {kwargs}"

                if filename:
                    with open(filename, "a", encoding="utf-8") as f:
                        f.write(log_message + "\n")
                else:
                    print(log_message)

                raise e

        return wrapper

    return decorator
