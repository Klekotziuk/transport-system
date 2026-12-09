"""Демонстрация работы системы управления транспортом."""
from vehicles import Car, Airplane, Boat

if __name__ == '__main__':
    # Создание объектов
    car = Car("Toyota Camry", 60, 8)
    airplane = Airplane("Boeing 737", 20000, 2500)
    boat = Boat("Sea Ray", 150, 30)

    # Отображение информации
    car.display_info()  # Название: Toyota Camry, Вместимость бака: 60 л, Текущий уровень топлива: 60 л.
    airplane.display_info()  # Название: Boeing 737, Вместимость бака: 20000 л, Текущий уровень топлива: 20000 л.
    boat.display_info()  # Название: Sea Ray, Вместимость бака: 150 л, Текущий уровень топлива: 150 л.

    # Заправка транспортных средств
    car.refuel(30)  # Ошибка: превышение вместимости топливного бака.
    airplane.refuel(10000)  # Ошибка: превышение вместимости топливного бака.
    boat.refuel(80)  # Ошибка: превышение вместимости топливного бака.

    # Расчёт расхода топлива
    car.calculate_fuel_consumption(150)  # Расход на 150 км: 12.00 л.
    airplane.calculate_fuel_consumption(3)  # Расход за 3 ч: 7500.00 л.
    boat.calculate_fuel_consumption(2)  # Расход за 2 ч: 60.00 л.
