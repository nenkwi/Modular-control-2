from typing import Generic, TypeVar
import math

T1 = TypeVar("T1", int, float)
T2 = TypeVar("T2", int, float)


class NumberPair(Generic[T1, T2]):
    """Шаблонний клас для зберігання та роботи з парою чисел різних типів (наприклад, int і float)."""

    def __init__(self, first: T1, second: T2) -> None:
        self.first = first
        self.second = second

    @property
    def first(self) -> T1:
        return self._first

    @first.setter
    def first(self, value: T1) -> None:
        self._first = self._validate_number(value, "першого")

    @property
    def second(self) -> T2:
        return self._second

    @second.setter
    def second(self, value: T2) -> None:
        self._second = self._validate_number(value, "другого")

    @staticmethod
    def _validate_number(value: object, label: str):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError(f"Значення {label} елемента має бути числом (int або float), отримано {type(value).__name__}.")
        if isinstance(value, float) and not math.isfinite(value):
            raise ValueError(f"Значення {label} елемента має бути скінченним числом.")
        return value

    def sum(self) -> float | int:
        return self._first + self._second

    def product(self) -> float | int:
        return self._first * self._second

    def __repr__(self) -> str:
        return (
            f"NumberPair(first={self._first!r} [{type(self._first).__name__}], "
            f"second={self._second!r} [{type(self._second).__name__}])"
        )


def parse_number(raw: str, expected_type: str, label: str):
    cleaned = raw.strip().replace(",", ".")
    if expected_type == "int":
        try:
            return int(cleaned)
        except ValueError as exc:
            raise ValueError(f"Для {label} елемента очікується ціле число (int), отримано '{raw.strip()}'.") from exc
    elif expected_type == "float":
        try:
            val = float(cleaned)
        except ValueError as exc:
            raise ValueError(f"Для {label} елемента очікується дробове число (float), отримано '{raw.strip()}'.") from exc
        if not math.isfinite(val):
            raise ValueError(f"Для {label} елемента потрібне скінченне число.")
        return val
    else:
        raise ValueError(f"Невідомий тип '{expected_type}'.")


def main() -> None:
    try:
        print("Оберіть типи для пари чисел (наприклад, 1 — int і float):")
        print("1 — перше число int, друге float")
        print("2 — перше число float, друге int")
        choice = input("Ваш вибір (1/2): ").strip()

        if choice == "1":
            t1, t2 = "int", "float"
        elif choice == "2":
            t1, t2 = "float", "int"
        else:
            raise ValueError(f"Невідомий вибір '{choice}'. Оберіть 1 або 2.")

        raw_first = input(f"Введіть перше число ({t1}): ")
        raw_second = input(f"Введіть друге число ({t2}): ")

        first_val = parse_number(raw_first, t1, "першого")
        second_val = parse_number(raw_second, t2, "другого")

        pair = NumberPair(first_val, second_val)
        print("\nСтворено об'єкт:", pair)
        print(f"Сума: {pair.sum()}")
        print(f"Добуток: {pair.product()}")

    except (ValueError, TypeError, EOFError, KeyboardInterrupt) as err:
        print(f"\nПомилка: {err}")


if __name__ == "__main__":
    main()