import json
import random
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


class WeatherAPISensor:
    """Отримує поточну температуру в Одесі з відкритого API Open-Meteo."""

    API_URL = (
        "https://api.open-meteo.com/v1/forecast"
        "?latitude=46.48&longitude=30.73&current=temperature_2m"
    )

    def __init__(self, timeout: float = 5.0) -> None:
        self._timeout = timeout

    def read_temperature(self) -> float:
        request = Request(
            self.API_URL,
            headers={"User-Agent": "TemperatureSensorHomework/1.0"},
        )
        try:
            with urlopen(request, timeout=self._timeout) as response:
                payload = json.loads(response.read().decode("utf-8"))
            return float(payload["current"]["temperature_2m"])
        except (HTTPError, URLError, TimeoutError, OSError) as exc:
            raise RuntimeError(f"Помилка мережі при запиті до API: {exc}") from exc
        except (KeyError, TypeError, ValueError, json.JSONDecodeError) as exc:
            raise RuntimeError(f"Некоректна відповідь від API погоди: {exc}") from exc

    def get_sensor_id(self) -> str:
        return "WAS26-Odesa"


class SimulatedSensor:
    """Симулює датчик температури з випадковим відхиленням навколо базового значення."""

    def __init__(self, base: float, deviation: float, sensor_id: str = "SIM-01") -> None:
        if deviation < 0:
            raise ValueError("Відхилення (deviation) не може бути від'ємним.")
        self.base = base
        self.deviation = deviation
        self._sensor_id = sensor_id

    def read_temperature(self) -> float:
        return self.base + random.uniform(-self.deviation, self.deviation)

    def get_sensor_id(self) -> str:
        return self._sensor_id


class FakeAlways25:
    """Фіктивний датчик для тестування, який завжди повертає 25.0 °C."""

    def read_temperature(self) -> float:
        return 25.0

    def get_sensor_id(self) -> str:
        return "Fake-25"


class BrokenSensor:
    """Несправний датчик, який завжди піднімає RuntimeError."""

    def read_temperature(self) -> float:
        raise RuntimeError("Датчик зламаний!")

    def get_sensor_id(self) -> str:
        return "BROKEN-999"
