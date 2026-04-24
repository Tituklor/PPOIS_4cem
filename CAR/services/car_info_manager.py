from storage.json_storage import JsonStorage


class CarInfoManager:
    """Поиск и вывод информации о моделях."""

    def __init__(self, storage: JsonStorage):
        self.storage = storage
        self.cars = self.storage.load()

    def get_all_cars(self) -> list:
        return self.cars

    def find_by_vin(self, vin: str) -> dict | None:
        """Находит автомобиль по VIN."""
        vin = vin.upper()
        for car in self.cars:
            if car["vin"] == vin:
                return car
        return None


    def get_available_cars(self) -> list:
        """Возвращает только доступные для продажи автомобили."""
        return [car for car in self.cars if car["status"] == "available"]