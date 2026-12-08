from dataclasses import dataclass


@dataclass
class BagOfBags:
    """Моделює легендарний «Пакет з пакетами» — невід'ємний елемент побуту."""

    outer_brand: str
    inner_bags_count: int
    location: str
    is_overflowing: bool

    def announce_status(self) -> None:
        """Виводить загальний стан пакета з пакетами."""
        overflow_note = (
            "ручки вже не витримують, пакети лізуть назовні"
            if self.is_overflowing
            else "поки тримається гідно, але це ненадовго"
        )
        print(
            f"[Стан] Головний пакет «{self.outer_brand}» ({self.location}) "
            f"містить усередині {self.inner_bags_count} пакетів — {overflow_note}."
        )

    def add_bag(self, new_brand: str = "безіменний кульочок") -> None:
        """Додає ще один пакет до колекції."""
        self.inner_bags_count += 1
        if self.inner_bags_count >= 15:
            self.is_overflowing = True
        print(
            f"[Поповнення] До пакета «{self.outer_brand}» ({self.location}) "
            f"урочисто запхали ще один пакет («{new_brand}»). "
            f"Тепер усередині вже {self.inner_bags_count} шт. — «колись точно знадобиться!»"
        )

    def rustle_ominously(self) -> None:
        """Зловісно шарудить у нічній тиші."""
        intensity = "як цілий ураган" if self.is_overflowing else "тихо, але тривожно"
        print(
            f"[Шурхіт] З боку «{self.location}» пакет «{self.outer_brand}» "
            f"самовільно зашарудів {intensity}, нагадуючи про свої "
            f"{self.inner_bags_count} внутрішніх пакетів о 3-й ночі."
        )

    def try_find_good_bag(self) -> None:
        """Спроба знайти всередині один нормальний, цілий пакет."""
        if self.inner_bags_count == 0:
            print(
                f"[Пошук] У пакеті «{self.outer_brand}» ({self.location}) порожньо! "
                "Це порушення законів природи."
            )
            return

        if self.is_overflowing:
            print(
                f"[Пошук] Ви потягнули один пакет із «{self.outer_brand}» ({self.location}), "
                f"і на підлогу вивалилася лавина з {min(self.inner_bags_count, 7)} "
                "дірявих маленьких кульочків. Цілий пакет доведеться шукати далі."
            )
        else:
            self.inner_bags_count -= 1
            print(
                f"[Пошук] Диво! З пакета «{self.outer_brand}» ({self.location}) "
                "вдалося дістати один ідеально складений, навіть не порваний пакет. "
                f"Усередині залишилося {self.inner_bags_count} шт."
            )


def main() -> None:
    kitchen_bag = BagOfBags(
        outer_brand="АТБ",
        inner_bags_count=18,
        location="під мийкою",
        is_overflowing=True,
    )
    balcony_bag = BagOfBags(
        outer_brand="Сільпо",
        inner_bags_count=6,
        location="на балконі",
        is_overflowing=False,
    )
    hallway_bag = BagOfBags(
        outer_brand="Епіцентр",
        inner_bags_count=14,
        location="у шафі біля входу",
        is_overflowing=False,
    )

    bags = [kitchen_bag, balcony_bag, hallway_bag]

    for index, bag in enumerate(bags, start=1):
        print(f"\n=== Пакет з пакетами #{index} ===")
        bag.announce_status()
        bag.rustle_ominously()
        bag.add_bag("Новус")
        bag.try_find_good_bag()


if __name__ == "__main__":
    main()
