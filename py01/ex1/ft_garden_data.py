class Plant:
    name: str
    height: int
    age_days: int

    def show(self) -> None:
        print(f"{self.name.capitalize()}: {self.height}cm, "
              f"{self.age_days} days old")


def ft_garden_data() -> None:
    rose = Plant()
    rose.name = "rose"
    rose.height = 25
    rose.age_days = 30

    sunflower = Plant()
    sunflower.name = "sunflower"
    sunflower.height = 80
    sunflower.age_days = 45

    cactus = Plant()
    cactus.name = "cactus"
    cactus.height = 15
    cactus.age_days = 120

    print("=== Garden Plant Registry ===")
    rose.show()
    sunflower.show()
    cactus.show()


if __name__ == "__main__":
    ft_garden_data()
