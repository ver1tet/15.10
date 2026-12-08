# Протоколи (`typing.Protocol` + `@runtime_checkable`)

Навчальний проєкт, що демонструє структурну типізацію в Python через протокол `TemperatureSensor` та чотири незалежні реалізації датчиків температури.

## Структура

```text
hw3_protocol/
├── sensors/
│   ├── __init__.py
│   ├── protocol.py
│   └── implementations.py
├── main.py
└── README.md
```

## Опис

- **`TemperatureSensor`** (`@runtime_checkable` `Protocol`) — визначає контракт із двома методами:
  - `read_temperature() -> float`
  - `get_sensor_id() -> str`
- **Реалізації датчиків:**
  - `WeatherAPISensor` (`"WAS26-Odesa"`) — отримує актуальну температуру в Одесі через відкритий API [Open-Meteo](https://open-meteo.com/) за допомогою `urllib.request` із обробкою мережевих помилок;
  - `SimulatedSensor(base, deviation)` (`"SIM-01"`) — повертає `base + random.uniform(-deviation, deviation)`;
  - `FakeAlways25` (`"Fake-25"`) — завжди повертає `25.0 °C`;
  - `BrokenSensor` (`"BROKEN-999"`) — завжди піднімає `RuntimeError("Датчик зламаний!")`.
- **`monitor_room(sensors)`** — опитує список датчиків і виводить температуру або повідомлення про помилку.
- У `main.py` додатково продемонстровано перевірку сумісності через `isinstance(..., TemperatureSensor)`.

## Запуск

```bash
python main.py
```
