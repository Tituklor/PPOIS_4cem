import re
from datetime import datetime
from storage.json_storage import JsonStorage


class ServiceManager:
    """Управление записями в сервисный центр."""

    def __init__(self, storage: JsonStorage):
        self.storage = storage
        self.records = self.storage.load()

    @staticmethod
    def _validate_date(date_str: str) -> None:
        pattern = r"^\d{2}\.\d{2}\.\d{4}$"
        if not re.match(pattern, date_str):
            raise ValueError("Ошибка: Дата должна быть в формате ДД.ММ.ГГГГ.")
        try:
            datetime.strptime(date_str, "%d.%m.%Y")
        except ValueError:
            raise ValueError("Ошибка: Указана несуществующая дата.")

    def create_service_record(self, car_vin: str, client_id: int, description: str, date: str, cost: float) -> dict:
        """Создает запись о сервисном обслуживании."""
        self._validate_date(date)
        if len(car_vin) < 5:
            raise ValueError("Ошибка: Некорректный VIN автомобиля.")
        if client_id < 1:
            raise ValueError("Ошибка: ID клиента должен быть положительным.")
        if cost < 0:
            raise ValueError("Ошибка: Стоимость работ не может быть отрицательной.")
        if len(description) < 3:
            raise ValueError("Ошибка: Описание должно содержать минимум 3 символа.")

        record_id = len(self.records) + 1
        record = {
            "id": record_id,
            "car_vin": car_vin.upper(),
            "client_id": client_id,
            "description": description,
            "date": date,
            "cost": cost,
            "status": "ожидает"
        }
        self.records.append(record)
        self.storage.save(self.records)
        print(f"Успешно: Заявка на сервис #{record_id} создана. Стоимость: ${cost:,.2f}.")
        return record

    def update_status(self, record_id: int, new_status: str) -> bool:
        """Обновляет статус сервисной заявки."""
        valid_statuses = ["ожидает", "в работе", "завершён"]
        if new_status not in valid_statuses:
            raise ValueError(f"Ошибка: Статус должен быть одним из {valid_statuses}.")

        for record in self.records:
            if record["id"] == record_id:
                record["status"] = new_status
                self.storage.save(self.records)
                print(f"Успешно: Статус заявки #{record_id} изменён на '{new_status}'.")
                return True
        print(f"Ошибка: Заявка с ID {record_id} не найдена.")
        return False

    def get_all_records(self) -> list:
        return self.records