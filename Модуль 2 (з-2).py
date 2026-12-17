import math


class RevolutionFigure:
    def __init__(self, name: str, height: float) -> None:
        if not name.strip():
            raise ValueError("Назва фігури не може бути порожньою.")
        if height <= 0:
            raise ValueError("Висота фігури має бути більшою за 0.")
        self.name = name.strip()
        self.height = height

    def volume(self) -> float:
        raise NotImplementedError("Метод volume() має бути реалізований у підкласі.")

    def surface_area(self) -> float:
        raise NotImplementedError("Метод surface_area() має бути реалізований у підкласі.")

    def info(self) -> str:
        return (
            f"[Фігура обертання] {self.name} | Висота: {self.height:.2f}, "
            f"Об'єм: {self.volume():.2f}, Площа поверхні: {self.surface_area():.2f}"
        )


class Cylinder(RevolutionFigure):
    """Додаткова фігура обертання для демонстрації поліморфізму в масиві."""

    def __init__(self, name: str, radius: float, height: float) -> None:
        super().__init__(name, height)
        if radius <= 0:
            raise ValueError("Радіус має бути більшим за 0.")
        self.radius = radius

    def volume(self) -> float:
        return math.pi * (self.radius ** 2) * self.height

    def surface_area(self) -> float:
        return 2 * math.pi * self.radius * (self.radius + self.height)

    def info(self) -> str:
        return (
            f"[Циліндр] {self.name} | R={self.radius:.2f}, H={self.height:.2f}, "
            f"V={self.volume():.2f}, S={self.surface_area():.2f}"
        )


class Cone(RevolutionFigure):
    def __init__(self, name: str, radius: float, height: float) -> None:
        super().__init__(name, height)
        if radius <= 0:
            raise ValueError("Радіус основи конуса має бути більшим за 0.")
        self.radius = radius

    @property
    def slant_height(self) -> float:
        return math.hypot(self.radius, self.height)

    def volume(self) -> float:
        return (1 / 3) * math.pi * (self.radius ** 2) * self.height

    def surface_area(self) -> float:
        return math.pi * self.radius * (self.radius + self.slant_height)

    def info(self) -> str:
        return (
            f"[Конус] {self.name} | R={self.radius:.2f}, H={self.height:.2f}, "
            f"Твірна={self.slant_height:.2f}, V={self.volume():.2f}, S={self.surface_area():.2f}"
        )


def read_positive_float(prompt: str) -> float:
    raw = input(prompt).strip().replace(",", ".")
    try:
        value = float(raw)
    except ValueError as exc:
        raise ValueError(f"Очікується число, отримано '{raw}'.") from exc
    if not math.isfinite(value) or value <= 0:
        raise ValueError("Число має бути скінченним і більшим за 0.")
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
    figures: list[RevolutionFigure] = []
    try:
        count = read_int("Скільки фігур додати в масив? ", min_value=1)
        for i in range(1, count + 1):
            print(f"\n--- Фігура #{i} ---")
            print("1 — Конус")
            print("2 — Циліндр")
            choice = input("Оберіть тип фігури (1/2): ").strip()

            name = input("Назва фігури: ").strip()
            if not name:
                raise ValueError("Назва фігури не може бути порожньою.")

            radius = read_positive_float("Радіус (R > 0): ")
            height = read_positive_float("Висота (H > 0): ")

            if choice == "1":
                figures.append(Cone(name, radius, height))
            elif choice == "2":
                figures.append(Cylinder(name, radius, height))
            else:
                raise ValueError(f"Невідомий вибір '{choice}'. Оберіть 1 або 2.")

        print("\n=== Дані про фігури з масиву ===")
        for idx, fig in enumerate(figures, start=1):
            print(f"{idx}. {fig.info()}")

    except (ValueError, EOFError, KeyboardInterrupt) as err:
        print(f"\nПомилка: {err}")


if __name__ == "__main__":
    main()