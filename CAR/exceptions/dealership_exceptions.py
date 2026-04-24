class DealershipError(Exception):

    pass


class CarNotFoundError(DealershipError):
    """Исключение: автомобиль не найден по VIN."""
    def __init__(self, vin: str):
        super().__init__(f"Ошибка: Автомобиль с VIN '{vin}' не найден в базе.")


class ClientNotFoundError(DealershipError):
    """Исключение: клиент не найден по ID."""
    def __init__(self, client_id: int):
        super().__init__(f"Ошибка: Клиент с ID {client_id} не найден.")


class SalespersonNotFoundError(DealershipError):
    """Исключение: продавец не найден по ID."""
    def __init__(self, salesperson_id: int):
        super().__init__(f"Ошибка: Продавец с ID {salesperson_id} не найден.")


class InvalidVINError(DealershipError):
    """Исключение: некорректный формат VIN."""
    def __init__(self, vin: str):
        super().__init__(f"Ошибка: Некорректный VIN '{vin}'. Длина должна быть не менее 5 символов.")


class NegativePriceError(DealershipError):
    """Исключение: цена меньше или равна нулю."""
    def __init__(self, price: float):
        super().__init__(f"Ошибка: Цена не может быть отрицательной или нулевой. Указано: ${price}.")


class ShowroomFullError(DealershipError):
    """Исключение: в салоне нет свободных мест."""
    def __init__(self, capacity: int):
        super().__init__(f"Ошибка: Выставочный зал заполнен (максимум {capacity} авто).")


class InvalidDateError(DealershipError):
    """Исключение: неверный формат даты."""
    def __init__(self, date: str):
        super().__init__(f"Ошибка: Некорректная дата '{date}'. Используйте формат ДД.ММ.ГГГГ.")


class TestDriveConflictError(DealershipError):
    """Исключение: автомобиль уже записан на тест-драйв."""
    def __init__(self, vin: str, date: str):
        super().__init__(f"Ошибка: Автомобиль {vin} уже записан на тест-драйв на {date}.")


class ServiceRecordNotFoundError(DealershipError):
    """Исключение: запись в сервис не найдена."""
    def __init__(self, record_id: int):
        super().__init__(f"Ошибка: Запись в сервис с ID {record_id} не найдена.")