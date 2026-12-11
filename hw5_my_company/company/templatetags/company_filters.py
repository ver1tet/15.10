from django import template

register = template.Library()


@register.filter(name="format_experience")
def format_experience(years: int) -> str:
    """Форматує кількість років досвіду з правильним українським відмінком."""
    try:
        num = int(years)
    except (TypeError, ValueError):
        return "Досвід не вказано"

    last_two = abs(num) % 100
    last_one = abs(num) % 10
    if 11 <= last_two <= 14:
        word = "років"
    elif last_one == 1:
        word = "рік"
    elif 2 <= last_one <= 4:
        word = "роки"
    else:
        word = "років"
    return f"{num} {word} досвіду"


@register.filter(name="format_budget")
def format_budget(amount: int) -> str:
    """Форматує бюджет проєкту у вигляді '$125 000'."""
    try:
        num = int(amount)
    except (TypeError, ValueError):
        return "За запитом"
    return f"${num:,}".replace(",", " ")


@register.filter(name="reading_time")
def reading_time(minutes: int) -> str:
    """Форматує орієнтовний час читання статті."""
    try:
        num = max(1, int(minutes))
    except (TypeError, ValueError):
        return "~1 хв читання"
    return f"~{num} хв читання"
