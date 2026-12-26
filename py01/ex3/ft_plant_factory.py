class Plant:
    def __init__(self, name: str, height: float, age_days: int) -> None:
        self.name = name
        self.height = height
        self.age_days = age_days

    def show(self) -> None:
        print(f"{self.name.capitalize()}: {self.height}cm, "
              f"{self.age_days} days old")

def ft_plant_factory() -> None:
    print("=== Plant Factory Output ===")
    flowers = Plant("Rose", 25.0, 30)
    flowers.show()


if __name__ == "__main__":
    ft_plant_factory()
        