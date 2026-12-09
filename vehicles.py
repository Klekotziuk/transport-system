"""Классы транспортных средств и декоратор проверки топлива."""

def validate_fuel_consumption(method):
    """
    Декоратор для проверки условий перед расчётом расхода топлива.
    Проверяет, что время или расстояние неотрицательны и достаточно топлива.
    """

    def wrapper(self, value):
        # вызов метода: method(self, value)
        if value < 0:
            print("Ошибка: значение не может быть отрицательным.")
            return

        consumption = method(self, value)

        if consumption is None:
            return None

        if consumption > self._current_fuel_level:
            print(f"Ошибка: недостаточно топлива для поездки. Нужно {consumption} л, в наличии {self._current_fuel_level} л. ")
            return None

        self._current_fuel_level -= consumption
        return consumption
        
    return wrapper


class Vehicle:
    """
    Базовый класс для транспортных средств.
    """

    def __init__(self, name, fuel_tank_capacity):
        self._name = name
        self._fuel_tank_capacity = fuel_tank_capacity
        self._current_fuel_level = self._fuel_tank_capacity

    def refuel(self, amount):
        """
        Заправка транспортного средства.
        """
        if amount <= 0:
            print("Ошибка: количество топлива должно быть положительным.")
            return
        elif amount + self._current_fuel_level > self._fuel_tank_capacity:
            print("Ошибка: превышение вместимости топливного бака.")
            return
        self._current_fuel_level += amount
        print(f"Заправлено {amount} л. Текущий уровень: {self._current_fuel_level} л.")
    
    def display_info(self):
        """
        Отображает основную информацию о транспортном средстве.
        """
        print(f"Название: {self._name}, Вместимость бака: {self._fuel_tank_capacity} л, Текущий уровень топлива: {self._current_fuel_level} л.")


class Car(Vehicle):
    """
    Класс для представления автомобиля.
    Наследует от Vehicle.
    """

    def __init__(self, name, fuel_tank_capacity, fuel_consumption_per_100km):
        super().__init__(name, fuel_tank_capacity)
        self._fuel_consumption_per_100km = fuel_consumption_per_100km

    @validate_fuel_consumption
    def calculate_fuel_consumption(self, distance):
        consumption = (distance / 100) * self._fuel_consumption_per_100km
        print(f"Расход на {distance} км: {consumption:.2f} л.")
        return consumption


class Airplane(Vehicle):
    """
    Класс для представления самолёта.
    Наследует от Vehicle.
    """

    def __init__(self, name, fuel_tank_capacity, fuel_consumption_per_hour):
        super().__init__(name, fuel_tank_capacity)
        self._fuel_consumption_per_hour = fuel_consumption_per_hour

    @validate_fuel_consumption
    def calculate_fuel_consumption(self, flight_time):
        consumption = flight_time * self._fuel_consumption_per_hour
        print(f"Расход за {flight_time} ч: {consumption:.2f} л.")
        return consumption


class Boat(Vehicle):
    """
    Класс для представления катера.
    Наследует от Vehicle.
    """

    def __init__(self, name, fuel_tank_capacity, fuel_consumption_per_hour):
        super().__init__(name, fuel_tank_capacity)
        self._fuel_consumption_per_hour = fuel_consumption_per_hour

    @validate_fuel_consumption
    def calculate_fuel_consumption(self, travel_time):
        consumption = travel_time * self._fuel_consumption_per_hour
        print(f"Расход за {travel_time} ч: {consumption:.2f} л.")
        return consumption
