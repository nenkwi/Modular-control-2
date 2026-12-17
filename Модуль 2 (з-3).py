from typing import Protocol, TypeVar


class Comparable(Protocol):
    def __lt__(self, other: object, /) -> bool: ...
    def __gt__(self, other: object, /) -> bool: ...
    def __le__(self, other: object, /) -> bool: ...
    def __ge__(self, other: object, /) -> bool: ...


T = TypeVar("T", bound=Comparable)


def find_in_range(items: list[T], min_val: T, max_val: T, inclusive: bool = True) -> list[T]:
    """
    Узагальнена (шаблонна) функція пошуку елементів у діапазоні [min_val; max_val]
    (або (min_val; max_val) при inclusive=False).
    """
    if min_val > max_val:
        raise ValueError(f"Нижня межа ({min_val!r}) не може бути більшою за верхню ({max_val!r}).")

    result: list[T] = []
    for item in items:
        try:
            in_range = (min_val <= item <= max_val) if inclusive else (min_val < item < max_val)
        except TypeError as exc:
            raise TypeError(
                f"Елемент {item!r} ({type(item).__name__}) несумісний для порівняння з межами."
            ) from exc

        if in_range:
            result.append(item)

    return result


def parse_typed_values(raw_list: str, data_type: str) -> list:
    parts = [p.strip() for p in raw_list.split(",") if p.strip()]
    if not parts:
        raise ValueError("Список елементів не може бути порожнім.")

    parsed = []
    for part in parts:
        if data_type == "int":
            try:
                parsed.append(int(part))
            except ValueError as exc:
                raise ValueError(f"'{part}' не є цілим числом (int).") from exc
        elif data_type == "float":
            try:
                val = float(part.replace(",", "."))
            except ValueError as exc:
                raise ValueError(f"'{part}' не є дробовим числом (float).") from exc
            parsed.append(val)
        elif data_type == "str":
            parsed.append(part)
        else:
            raise ValueError(f"Непідтримуваний тип даних '{data_type}'.")
    return parsed


def parse_single_bound(raw_val: str, data_type: str, bound_name: str):
    val = raw_val.strip()
    if not val:
        raise ValueError(f"Межа '{bound_name}' не може бути порожньою.")
    if data_type == "int":
        try:
            return int(val)
        except ValueError as exc:
            raise ValueError(f"Межа '{bound_name}' має бути цілим числом, отримано '{val}'.") from exc
    if data_type == "float":
        try:
            return float(val.replace(",", "."))
        except ValueError as exc:
            raise ValueError(f"Межа '{bound_name}' має бути числом, отримано '{val}'.") from exc
    return val


def main() -> None:
    try:
        print("Оберіть тип елементів для перевірки:")
        print("1 — Цілі числа (int)")
        print("2 — Дробові числа (float)")
        print("3 — Рядки (str, за алфавітом)")
        mode = input("Ваш вибір (1/2/3): ").strip()

        type_map = {"1": "int", "2": "float", "3": "str"}
        if mode not in type_map:
            raise ValueError(f"Невідомий тип '{mode}'. Оберіть 1, 2 або 3.")
        data_type = type_map[mode]

        raw_items = input("Введіть елементи масиву через кому (наприклад: 10, 5, 22, 8, 15): ")
        items = parse_typed_values(raw_items, data_type)

        raw_min = input("Введіть нижню межу діапазону: ")
        raw_max = input("Введіть верхню межу діапазону: ")

        min_val = parse_single_bound(raw_min, data_type, "нижня межа")
        max_val = parse_single_bound(raw_max, data_type, "верхня межа")

        inc_raw = input("Включати межі діапазону? (так/ні, за замовчуванням так): ").strip().lower()
        if inc_raw in ("", "так", "т", "yes", "y", "true", "1"):
            inclusive = True
        elif inc_raw in ("ні", "н", "no", "n", "false", "0"):
            inclusive = False
        else:
            raise ValueError(f"Некоректне значення '{inc_raw}'. Введіть 'так' або 'ні'.")

        found = find_in_range(items, min_val, max_val, inclusive=inclusive)
        bracket_open = "[" if inclusive else "("
        bracket_close = "]" if inclusive else ")"
        print(f"\nЗнайдені елементи в діапазоні {bracket_open}{min_val!r}; {max_val!r}{bracket_close}: {found}")

    except (ValueError, TypeError, EOFError, KeyboardInterrupt) as err:
        print(f"\nПомилка: {err}")


if __name__ == "__main__":
    main()