import re
from datetime import datetime


class TestDrive:
    """
    Класс записи на тест-драйв.
    """
    _counter = 1

    def __init__(self, client_id: int, car_vin: str, date: str, notes: str = ""):
        self.id = TestDrive._counter
        TestDrive._counter += 1

        if client_id < 1:
            raise ValueError("Ошибка: ID клиента должен быть положительным числом.")
        self.client_id = client_id

        if not car_vin or len(car_vin) < 5:
            raise ValueError("Ошибка: Некорректный VIN автомобиля.")
        self.car_vin = car_vin.upper()

        self._validate_date(date)
        self.date = date

        self.notes = notes
        self.status = "запланирован"  # возможные значения: запланирован, завершён, отменён

    @staticmethod
    def _validate_date(date_str: str):
        """Проверяет формат и корректность даты ДД.ММ.ГГГГ"""
        pattern = r"^\d{2}\.\d{2}\.\d{4}$"
        if not re.match(pattern, date_str):
            raise ValueError("Ошибка: Дата должна быть в формате ДД.ММ.ГГГГ.")
        try:
            datetime.strptime(date_str, "%d.%m.%Y")
        except ValueError:
            raise ValueError("Ошибка: Указана несуществующая дата (например, 31.02.2025).")

    def __str__(self):
        return (f"Тест-драйв #{self.id} | Авто: {self.car_vin} | "
                f"Клиент: {self.client_id} | Дата: {self.date} | Статус: {self.status}")

