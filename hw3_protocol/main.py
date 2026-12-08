from sensors import (
    BrokenSensor,
    FakeAlways25,
    SimulatedSensor,
    TemperatureSensor,
    WeatherAPISensor,
)


def monitor_room(sensors: list[TemperatureSensor]) -> None:
    """Опитує всі датчики зі списку та виводить температуру або повідомлення про помилку."""
    for sensor in sensors:
        sensor_id = sensor.get_sensor_id()
        try:
            temperature = sensor.read_temperature()
            print(f"[{sensor_id}] Температура: {temperature:.1f} °C")
        except Exception as error:
            print(f"[{sensor_id}] ПОМИЛКА: {error}")


def main() -> None:
    sensors: list[TemperatureSensor] = [
        WeatherAPISensor(),
        SimulatedSensor(base=21.5, deviation=3.0),
        FakeAlways25(),
        BrokenSensor(),
    ]

    print("=== Моніторинг температури ===")
    monitor_room(sensors)

    print("\n=== Перевірка сумісності з протоколом TemperatureSensor ===")
    print(f"WeatherAPISensor -> {isinstance(WeatherAPISensor(), TemperatureSensor)}")
    print(f"SimulatedSensor  -> {isinstance(SimulatedSensor(21.5, 3.0), TemperatureSensor)}")
    print(f"FakeAlways25     -> {isinstance(FakeAlways25(), TemperatureSensor)}")
    print(f"BrokenSensor     -> {isinstance(BrokenSensor(), TemperatureSensor)}")
    print(f"{{'temp': 22}}     -> {isinstance({'temp': 22}, TemperatureSensor)}")


if __name__ == "__main__":
    main()
