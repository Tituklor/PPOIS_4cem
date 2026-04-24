import re
from datetime import datetime
from storage.json_storage import JsonStorage


class TestDriveManager:
    """Управление записями на тест-драйв."""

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

    def schedule_test_drive(self, car_vin: str, client_id: int, date: str, notes: str = "") -> dict:
        """Создает новую запись на тест-драйв."""
        self._validate_date(date)
        if len(car_vin) < 5:
            raise ValueError("Ошибка: Некорректный VIN автомобиля.")
        if client_id < 1:
            raise ValueError("Ошибка: ID клиента должен быть положительным.")

        record_id = len(self.records) + 1
        record = {
            "id": record_id,
            "car_vin": car_vin.upper(),
            "client_id": client_id,
            "date": date,
            "notes": notes,
            "status": "запланирован"
        }
        self.records.append(record)
        self.storage.save(self.records)
        print(f"Успешно: Тест-драйв #{record_id} запланирован на {date}.")
        return record

    def update_status(self, record_id: int, new_status: str) -> bool:
        """Меняет статус тест-драйва (завершён, отменён)."""
        valid_statuses = ["запланирован", "завершён", "отменён"]
        if new_status not in valid_statuses:
            raise ValueError(f"Ошибка: Статус должен быть одним из {valid_statuses}.")

        for record in self.records:
            if record["id"] == record_id:
                record["status"] = new_status
                self.storage.save(self.records)
                print(f"Успешно: Статус тест-драйва #{record_id} изменён на '{new_status}'.")
                return True
        print(f"Ошибка: Запись с ID {record_id} не найдена.")
        return False

    def get_all_records(self) -> list:
        return self.records