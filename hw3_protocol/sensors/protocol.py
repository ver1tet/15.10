from typing import Protocol, runtime_checkable


@runtime_checkable
class TemperatureSensor(Protocol):
    """Протокол (контракт) для датчиків температури."""

    def read_temperature(self) -> float:
        """Повертає поточну температуру в градусах Цельсія."""
        ...

    def get_sensor_id(self) -> str:
        """Повертає унікальний ідентифікатор датчика."""
        ...
