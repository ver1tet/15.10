from dataclasses import InitVar, dataclass

WEAK_PINS = {"0000", "1111", "1234", "4321", "9999"}


@dataclass
class BankAccount:
    """Моделює банківський рахунок із захистом критичних даних через інкапсуляцію."""

    owner: str
    currency: str
    initial_balance: InitVar[float] = 0.0
    pin_code: InitVar[str] = "4821"

    def __post_init__(self, initial_balance: float, pin_code: str) -> None:
        if not isinstance(self.owner, str) or not self.owner.strip():
            raise ValueError("Ім'я власника рахунку не може бути порожнім.")
        if not isinstance(self.currency, str) or len(self.currency.strip()) != 3:
            raise ValueError("Валюта має бути трилітерним кодом (наприклад, UAH, USD, EUR).")

        self.owner = self.owner.strip()
        self.currency = self.currency.strip().upper()
        self.__balance: float = 0.0
        self.__pin_code: str = ""

        self.balance = initial_balance
        self.pin_code = pin_code

    @property
    def balance(self) -> float:
        """Повертає поточний баланс рахунку."""
        return self.__balance

    @balance.setter
    def balance(self, value: float) -> None:
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise ValueError("Баланс має бути числом.")
        if value < 0:
            raise ValueError("Баланс не може бути від'ємним.")
        self.__balance = round(float(value), 2)

    @property
    def pin_code(self) -> str:
        """Повертає замаскований PIN-код, не розкриваючи реальне значення."""
        return "****"

    @pin_code.setter
    def pin_code(self, value: str) -> None:
        if not isinstance(value, str) or not value.isdigit() or len(value) != 4:
            raise ValueError("PIN-код має складатися рівно з 4 цифр.")
        if value in WEAK_PINS or len(set(value)) == 1:
            raise ValueError("Обраний PIN-код занадто слабкий. Оберіть надійнішу комбінацію.")
        self.__pin_code = value

    def __verify_pin(self, pin_code: str) -> None:
        if pin_code != self.__pin_code:
            raise ValueError("Невірний PIN-код.")

    def deposit(self, amount: float) -> None:
        """Поповнює рахунок на вказану суму."""
        if not isinstance(amount, (int, float)) or isinstance(amount, bool) or amount <= 0:
            raise ValueError("Сума поповнення має бути додатною.")
        self.balance = self.__balance + amount
        print(
            f"[Поповнення] Рахунок «{self.owner}» поповнено на {amount:.2f} {self.currency}. "
            f"Новий баланс: {self.__balance:.2f} {self.currency}."
        )

    def withdraw(self, amount: float, pin_code: str) -> None:
        """Знімає кошти з рахунку після перевірки PIN-коду та балансу."""
        self.__verify_pin(pin_code)
        if not isinstance(amount, (int, float)) or isinstance(amount, bool) or amount <= 0:
            raise ValueError("Сума зняття має бути додатною.")
        if amount > self.__balance:
            raise ValueError(
                f"Недостатньо коштів: спроба зняти {amount:.2f} {self.currency}, "
                f"доступно {self.__balance:.2f} {self.currency}."
            )
        self.balance = self.__balance - amount
        print(
            f"[Зняття] З рахунку «{self.owner}» знято {amount:.2f} {self.currency}. "
            f"Залишок: {self.__balance:.2f} {self.currency}."
        )

    def transfer_to(self, target: "BankAccount", amount: float, pin_code: str) -> None:
        """Переказує кошти на інший рахунок у тій самій валюті."""
        if not isinstance(target, BankAccount):
            raise ValueError("Отримувач має бути об'єктом BankAccount.")
        if target is self:
            raise ValueError("Неможливо переказати кошти на той самий рахунок.")
        if target.currency != self.currency:
            raise ValueError(
                f"Невідповідність валют: {self.currency} -> {target.currency}."
            )

        self.__verify_pin(pin_code)
        if not isinstance(amount, (int, float)) or isinstance(amount, bool) or amount <= 0:
            raise ValueError("Сума переказу має бути додатною.")
        if amount > self.__balance:
            raise ValueError("Недостатньо коштів для переказу.")

        self.balance = self.__balance - amount
        target.balance = target.balance + amount
        print(
            f"[Переказ] «{self.owner}» -> «{target.owner}»: {amount:.2f} {self.currency}. "
            f"Баланс відправника: {self.__balance:.2f} {self.currency}."
        )

    def change_pin(self, old_pin: str, new_pin: str) -> None:
        """Змінює PIN-код після підтвердження поточного."""
        self.__verify_pin(old_pin)
        if old_pin == new_pin:
            raise ValueError("Новий PIN-код має відрізнятися від поточного.")
        self.pin_code = new_pin
        print(f"[Безпека] PIN-код для рахунку «{self.owner}» успішно змінено.")

    def print_statement(self) -> None:
        """Виводить коротку виписку про стан рахунку."""
        print(
            f"[Виписка] Власник: {self.owner} | "
            f"Баланс: {self.balance:.2f} {self.currency} | "
            f"PIN: {self.pin_code}"
        )
