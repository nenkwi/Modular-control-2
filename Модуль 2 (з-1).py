class University:
    def __init__(self, name: str, city: str) -> None:
        if not name.strip() or not city.strip():
            raise ValueError("Назва університету та місто не можуть бути порожніми.")
        self.name = name.strip()
        self.city = city.strip()

    def info(self) -> str:
        return f"[Університет] Назва: {self.name}, Місто: {self.city}"


class Faculty(University):
    def __init__(self, name: str, city: str, faculty_name: str, dean: str) -> None:
        super().__init__(name, city)
        if not faculty_name.strip() or not dean.strip():
            raise ValueError("Назва факультету та ПІБ декана не можуть бути порожніми.")
        self.faculty_name = faculty_name.strip()
        self.dean = dean.strip()

    def info(self) -> str:
        return (
            f"[Факультет] {self.faculty_name} | Університет: {self.name} "
            f"({self.city}), Декан: {self.dean}"
        )


class Department(Faculty):
    def __init__(
        self,
        name: str,
        city: str,
        faculty_name: str,
        dean: str,
        department_name: str,
        staff_count: int,
    ) -> None:
        super().__init__(name, city, faculty_name, dean)
        if not department_name.strip():
            raise ValueError("Назва кафедри не може бути порожньою.")
        if staff_count <= 0:
            raise ValueError("Кількість викладачів має бути додатним цілим числом.")
        self.department_name = department_name.strip()
        self.staff_count = staff_count

    def info(self) -> str:
        return (
            f"[Кафедра] {self.department_name} | Факультет: {self.faculty_name}, "
            f"Університет: {self.name} ({self.city}), Викладачів: {self.staff_count}"
        )


def read_non_empty(prompt: str) -> str:
    value = input(prompt).strip()
    if not value:
        raise ValueError(f"Поле '{prompt.rstrip(' :')}' не може бути порожнім.")
    return value


def read_int(prompt: str, min_value: int = 1) -> int:
    raw = input(prompt).strip()
    try:
        value = int(raw)
    except ValueError as exc:
        raise ValueError(f"Очікується ціле число, отримано '{raw}'.") from exc
    if value < min_value:
        raise ValueError(f"Значення має бути не меншим за {min_value}.")
    return value


def main() -> None:
    objects: list[University] = []
    try:
        count = read_int("Скільки об'єктів хочете додати в масив? ", min_value=1)
        for i in range(1, count + 1):
            print(f"\n--- Об'єкт #{i} ---")
            print("1 — Університет")
            print("2 — Факультет")
            print("3 — Кафедра")
            choice = input("Оберіть тип (1/2/3): ").strip()

            u_name = read_non_empty("Назва університету: ")
            city = read_non_empty("Місто: ")

            if choice == "1":
                objects.append(University(u_name, city))
            elif choice == "2":
                f_name = read_non_empty("Назва факультету: ")
                dean = read_non_empty("ПІБ декана: ")
                objects.append(Faculty(u_name, city, f_name, dean))
            elif choice == "3":
                f_name = read_non_empty("Назва факультету: ")
                dean = read_non_empty("ПІБ декана: ")
                d_name = read_non_empty("Назва кафедри: ")
                staff = read_int("Кількість викладачів: ", min_value=1)
                objects.append(Department(u_name, city, f_name, dean, d_name, staff))
            else:
                raise ValueError(f"Невідомий тип об'єкта '{choice}'. Оберіть 1, 2 або 3.")

        print("\n=== Результат виводу масиву об'єктів ===")
        for idx, item in enumerate(objects, start=1):
            print(f"{idx}. {item.info()}")

    except (ValueError, EOFError, KeyboardInterrupt) as err:
        print(f"\nПомилка: {err}")


if __name__ == "__main__":
    main()