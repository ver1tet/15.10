from finance import BankAccount


def main() -> None:
    print("=== Створення рахунків ===")
    alice = BankAccount(owner="Олена Коваленко", currency="UAH", initial_balance=15000, pin_code="2947")
    bob = BankAccount(owner="Іван Шевченко", currency="UAH", initial_balance=3200, pin_code="7391")
    usd_account = BankAccount(owner="Олена Коваленко (USD)", currency="USD", initial_balance=500, pin_code="6184")

    alice.print_statement()
    bob.print_statement()
    usd_account.print_statement()

    print("\n=== Коректні операції ===")
    alice.deposit(2500)
    alice.withdraw(1200, pin_code="2947")
    alice.transfer_to(bob, 4000, pin_code="2947")
    alice.change_pin(old_pin="2947", new_pin="8539")

    alice.print_statement()
    bob.print_statement()

    print("\n=== Демонстрація інкапсуляції та обробки помилок (ValueError) ===")
    invalid_actions = [
        ("Від'ємний баланс через властивість", lambda: setattr(alice, "balance", -100)),
        ("Слабкий PIN-код", lambda: setattr(alice, "pin_code", "1234")),
        ("Невірний PIN при знятті", lambda: alice.withdraw(500, pin_code="2947")),
        ("Зняття суми більшої за баланс", lambda: alice.withdraw(999999, pin_code="8539")),
        ("Переказ між різними валютами", lambda: alice.transfer_to(usd_account, 100, pin_code="8539")),
    ]

    for title, action in invalid_actions:
        try:
            action()
        except ValueError as error:
            print(f"[Помилка] {title}: {error}")


if __name__ == "__main__":
    main()
