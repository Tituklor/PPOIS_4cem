import re
from datetime import datetime
from storage.json_storage import JsonStorage


class CarSaleManager:
    """Управление операциями продажи автомобилей."""

    def __init__(self, storage: JsonStorage):
        self.storage = storage
        self.sales = self.storage.load()

    @staticmethod
    def _validate_date(date_str: str) -> None:
        pattern = r"^\d{2}\.\d{2}\.\d{4}$"
        if not re.match(pattern, date_str):
            raise ValueError("Ошибка: Дата должна быть в формате ДД.ММ.ГГГГ.")
        try:
            datetime.strptime(date_str, "%d.%m.%Y")
        except ValueError:
            raise ValueError("Ошибка: Указана несуществующая дата.")

    def record_sale(self, car_vin: str, client_id: int, salesperson_id: int, price: float, date: str) -> dict:
        """Оформляет продажу и сохраняет запись."""
        self._validate_date(date)
        if price <= 0:
            raise ValueError("Ошибка: Цена должна быть больше 0.")
        if len(car_vin) < 5:
            raise ValueError("Ошибка: Некорректный VIN автомобиля.")

        sale_id = len(self.sales) + 1
        #обычный Python-словарь
        sale = {
            "id": sale_id,
            "car_vin": car_vin.upper(),
            "client_id": client_id,
            "salesperson_id": salesperson_id,
            "price": price,
            "date": date,
            "status": "оформлен"
        }
        self.sales.append(sale)
        self.storage.save(self.sales)
        print(f"Успешно: Продажа #{sale_id} оформлена на сумму ${price:,.2f}.")
        return sale

    def get_all_sales(self) -> list:
        return self.sales

    def get_total_revenue(self) -> float:
        """Возвращает общую выручку только по оформленным продажам."""
        return sum(s["price"] for s in self.sales if s["status"] == "оформлен")