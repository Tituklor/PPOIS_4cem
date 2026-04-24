import re
from datetime import datetime
from storage.json_storage import JsonStorage


class PreparationManager:
    """Управление подготовкой автомобилей к продаже."""

    def __init__(self, storage: JsonStorage):
        self.storage = storage
        self.preparations = self.storage.load()

    @staticmethod
    def _validate_date(date_str: str) -> None:
        pattern = r"^\d{2}\.\d{2}\.\d{4}$"
        if not re.match(pattern, date_str):
            raise ValueError("Ошибка: Дата должна быть в формате ДД.ММ.ГГГГ.")
        try:
            datetime.strptime(date_str, "%d.%m.%Y")
        except ValueError:
            raise ValueError("Ошибка: Указана несуществующая дата.")

    def start_preparation(self, car_vin: str, date: str, steps: list[str]) -> dict:
        """Начинает процесс подготовки автомобиля."""
        self._validate_date(date)
        if len(car_vin) < 5:
            raise ValueError("Ошибка: Некорректный VIN автомобиля.")
        if not steps:
            raise ValueError("Ошибка: Укажите хотя бы один этап подготовки.")

        prep_id = len(self.preparations) + 1
        preparation = {
            "id": prep_id,
            "car_vin": car_vin.upper(),
            "date": date,
            "steps": steps,
            "current_step_index": 0,
            "status": "готовится"
        }
        self.preparations.append(preparation)
        self.storage.save(self.preparations)
        print(f"Успешно: Подготовка авто {car_vin.upper()} начата. Этапов: {len(steps)}.")
        return preparation

    def complete_step(self, prep_id: int) -> bool:
        """Отмечает выполнение следующего этапа подготовки."""
        for prep in self.preparations:
            if prep["id"] == prep_id:
                if prep["status"] == "готово":
                    print("Информация: Подготовка уже завершена.")
                    return False

                prep["current_step_index"] += 1
                if prep["current_step_index"] >= len(prep["steps"]):
                    prep["status"] = "готово"
                    print(f"Успешно: Все этапы подготовки #{prep_id} завершены. Автомобиль готов к продаже.")
                else:
                    print(f"Информация: Этап {prep['current_step_index']} из {len(prep['steps'])} завершен.")

                self.storage.save(self.preparations)
                return True
        print(f"Ошибка: Запись подготовки с ID {prep_id} не найдена.")
        return False

    def get_all_preparations(self) -> list:
        return self.preparations