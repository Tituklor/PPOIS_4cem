from models.car import Car


class Showroom:
    """
    Класс выставочного пространства. Хранит список машин.
    """

    def __init__(self, name: str, capacity: int):
        self.name = name
        self.capacity = capacity  # Вместимость салона
        self.cars = []  # Список объектов Car

    def add_car(self, car: Car) -> bool:
        """
        Добавляет машину в салон.
        Возвращает True, если успешно, False, если места нет или машина уже есть.
        """
        # Проверка: не превышает ли количество машин вместимость
        if len(self.cars) >= self.capacity:
            print(f"Ошибка: В салоне '{self.name}' нет свободных мест.")
            return False

        # Проверка: нет ли уже машины с таким VIN
        for existing_car in self.cars:
            if existing_car.vin == car.vin:
                print(f"Ошибка: Машина с VIN {car.vin} уже есть в салоне.")
                return False

        self.cars.append(car)
        print(f"Успешно: Машина {car.brand} {car.model} добавлена в салон.")
        return True

    def get_available_cars(self) -> list:
        """
        Возвращает список только доступных для продажи машин.
        """
        available = []
        for car in self.cars:
            if car.status == "available":
                available.append(car)
        return available

    def find_car_by_vin(self, vin: str) -> Car | None:
        """
        Ищет машину по VIN номеру.
        Возвращает объект Car или None, если не найдено.
        """
        vin = vin.upper()
        for car in self.cars:
            if car.vin == vin:
                return car
        return None

    def __str__(self):
        return f"Салон '{self.name}' (Машин: {len(self.cars)}/{self.capacity})"


if __name__ == "__main__":
    # Тестируем работу салона
    showroom = Showroom("Автосалон Центр", 5)

    car1 = Car("AAA111", "Kia", "Rio", 2021, 15000)
    car2 = Car("BBB222", "Hyundai", "Solaris", 2022, 18000)

    showroom.add_car(car1)
    showroom.add_car(car2)

    print(showroom)

    # Пытаемся добавить машину с уже существующим VIN
    # showroom.add_car(Car("AAA111", "Kia", "Rio", 2021, 15000))

    # Ищем машину
    found = showroom.find_car_by_vin("aaa111")
    if found:
        print("Найдена:", found)