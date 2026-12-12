import hashlib
from dataclasses import dataclass


@dataclass
class InMemoryUser:
    username: str
    email: str
    password_hash: str


def _hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


# Сховище користувачів у пам'яті (без моделей та БД)
USERS_STORE: dict[str, InMemoryUser] = {
    "demo": InMemoryUser(
        username="demo",
        email="demo@novasphere.ua",
        password_hash=_hash_password("demo1234"),
    )
}


def register_user(username: str, email: str, password: str) -> tuple[bool, str]:
    clean_username = username.strip()
    clean_email = email.strip().lower()

    if len(clean_username) < 3:
        return False, "Логін має містити щонайменше 3 символи."
    if "@" not in clean_email or "." not in clean_email.split("@")[-1]:
        return False, "Вкажіть коректну адресу електронної пошти."
    if len(password) < 6:
        return False, "Пароль має містити щонайменше 6 символів."
    if clean_username in USERS_STORE:
        return False, f"Користувач із логіном «{clean_username}» вже існує."

    USERS_STORE[clean_username] = InMemoryUser(
        username=clean_username,
        email=clean_email,
        password_hash=_hash_password(password),
    )
    return True, "Реєстрація успішна!"


def authenticate_user(username: str, password: str) -> InMemoryUser | None:
    user = USERS_STORE.get(username.strip())
    if not user:
        return None
    if user.password_hash != _hash_password(password):
        return None
    return user
