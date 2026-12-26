class Plant:
    name: str
    height: float
    age_days: int

    def show(self) -> None:
        print(f"{self.name.capitalize()}: {self.height}cm, "
              f"{self.age_days} days old")

    def age(self) -> None:
        self.age_days += 1

    def grow(self) -> None:
        self.height = round(self.height + 0.8, 1)


def ft_plant_growth() -> None:
    rose = Plant()
    rose.name = "Rose"
    rose.height = 25.0
    rose.age_days = 30
    start = rose.height
    print("=== Garden Plant Growth ===")
    rose.show()
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        rose.age()
        rose.grow()
        rose.show()
    end = round(rose.height - start, 1)
    print(f"Growth this week: {end}cm")


if __name__ == "__main__":
    ft_plant_growth()
