"""Демонстрация работы системы управления транспортом."""

from vehicles import Airplane, Boat, Car

if __name__ == "__main__":
    # Создание объектов
    car = Car("Toyota Camry", 60, 8)
    airplane = Airplane("Boeing 737", 20000, 2500)
    boat = Boat("Sea Ray", 150, 30)

    # Отображение информации
    car.display_info()
    airplane.display_info()
    boat.display_info()

    # Заправка транспортных средств
    car.refuel(30)
    airplane.refuel(10000)
    boat.refuel(80)

    # Расчёт расхода топлива
    car.calculate_fuel_consumption(150)
    airplane.calculate_fuel_consumption(3)
    boat.calculate_fuel_consumption(2)
