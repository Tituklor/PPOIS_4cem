import re
from datetime import datetime


class ServiceRecord:
    """
    Класс записи о сервисном обслуживании или ремонте.
    """
    _counter = 1

    def __init__(self, car_vin: str, client_id: int, description: str, date: str, cost: float):
        self.id = ServiceRecord._counter
        ServiceRecord._counter += 1

        if not car_vin or len(car_vin) < 5:
            raise ValueError("Ошибка: Некорректный VIN автомобиля.")
        self.car_vin = car_vin.upper()

        if client_id < 1:
            raise ValueError("Ошибка: ID клиента должен быть положительным числом.")
        self.client_id = client_id

        if not description or len(description) < 3:
            raise ValueError("Ошибка: Описание работ должно содержать минимум 3 символа.")
        self.description = description

        self._validate_date(date)
        self.date = date

        if cost < 0:
            raise ValueError("Ошибка: Стоимость работ не может быть отрицательной.")
        self.cost = cost

        self.status = "pending"  # pending, in_progress, completed

    @staticmethod
    def _validate_date(date_str: str):
        pattern = r"^\d{2}\.\d{2}\.\d{4}$"
        if not re.match(pattern, date_str):
            raise ValueError("Ошибка: Дата должна быть в формате ДД.ММ.ГГГГ.")
        try:
            datetime.strptime(date_str, "%d.%m.%Y")
        except ValueError:
            raise ValueError("Ошибка: Указана несуществующая дата.")

    def __str__(self):
        cost_formatted = f"${self.cost:,.2f}"
        return (f"Сервис #{self.id} | Авто: {self.car_vin} | Клиент: {self.client_id} | "
                f"Дата: {self.date} | Стоимость: {cost_formatted} | Статус: {self.status}")


