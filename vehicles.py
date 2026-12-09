"""Классы транспортных средств и декоратор проверки топлива."""

# pylint: disable=protected-access

from typing import Callable, Optional


def validate_fuel_consumption(method: Callable) -> Callable:
    """Проверяет условия перед расчётом расхода топлива."""

    def wrapper(self, value: float) -> Optional[float]:
        """Проверяет значение и списывает топливо при успехе."""
        if value < 0:
            print("Ошибка: значение не может быть отрицательным.")
            return None

        consumption = method(self, value)

        if consumption is None:
            return None

        if consumption > self._current_fuel_level:
            print(
                f"Ошибка: недостаточно топлива для поездки. "
                f"Нужно {consumption} л, "
                f"в наличии {self._current_fuel_level} л."
            )
            return None

        self._current_fuel_level -= consumption
        return consumption

    return wrapper


class Vehicle:
    """Базовый класс для транспортных средств."""

    def __init__(self, name: str, fuel_tank_capacity: float) -> None:
        """Сохраняет имя и создаёт полный бак."""
        self._name = name
        self._fuel_tank_capacity = fuel_tank_capacity
        self._current_fuel_level = self._fuel_tank_capacity

    def refuel(self, amount: float) -> None:
        """Заправляет транспорт на amount литров."""
        if amount <= 0:
            print(
                "Ошибка: количество топлива должно быть "
                "положительным."
            )
            return
        if (
            amount + self._current_fuel_level
            > self._fuel_tank_capacity
        ):
            print("Ошибка: превышение вместимости топливного бака.")
            return
        self._current_fuel_level += amount
        print(
            f"Заправлено {amount} л. "
            f"Текущий уровень: {self._current_fuel_level} л."
        )

    def display_info(self) -> None:
        """Выводит информацию о транспортном средстве."""
        print(
            f"Название: {self._name}, "
            f"Вместимость бака: {self._fuel_tank_capacity} л, "
            f"Текущий уровень топлива: "
            f"{self._current_fuel_level} л."
        )


class Car(Vehicle):
    """Автомобиль с расходом топлива на 100 км."""

    def __init__(
        self,
        name: str,
        fuel_tank_capacity: float,
        fuel_consumption_per_100km: float,
    ) -> None:
        """Сохраняет параметры автомобиля и его расход."""
        super().__init__(name, fuel_tank_capacity)
        self._fuel_consumption_per_100km = fuel_consumption_per_100km

    @validate_fuel_consumption
    def calculate_fuel_consumption(self, distance: float) -> float:
        """Считает и выводит расход на distance километров."""
        consumption = (
            distance / 100 * self._fuel_consumption_per_100km
        )
        print(f"Расход на {distance} км: {consumption:.2f} л.")
        return consumption


class Airplane(Vehicle):
    """Самолёт с часовым расходом топлива."""

    def __init__(
        self,
        name: str,
        fuel_tank_capacity: float,
        fuel_consumption_per_hour: float,
    ) -> None:
        """Сохраняет параметры самолёта и его расход."""
        super().__init__(name, fuel_tank_capacity)
        self._fuel_consumption_per_hour = fuel_consumption_per_hour

    @validate_fuel_consumption
    def calculate_fuel_consumption(
        self,
        flight_time: float,
    ) -> float:
        """Считает и выводит расход за flight_time часов."""
        consumption = flight_time * self._fuel_consumption_per_hour
        print(f"Расход за {flight_time} ч: {consumption:.2f} л.")
        return consumption


class Boat(Vehicle):
    """Катер с часовым расходом топлива."""

    def __init__(
        self,
        name: str,
        fuel_tank_capacity: float,
        fuel_consumption_per_hour: float,
    ) -> None:
        """Сохраняет параметры катера и его расход."""
        super().__init__(name, fuel_tank_capacity)
        self._fuel_consumption_per_hour = fuel_consumption_per_hour

    @validate_fuel_consumption
    def calculate_fuel_consumption(
        self,
        travel_time: float,
    ) -> float:
        """Считает и выводит расход за travel_time часов."""
        consumption = travel_time * self._fuel_consumption_per_hour
        print(f"Расход за {travel_time} ч: {consumption:.2f} л.")
        return consumption
