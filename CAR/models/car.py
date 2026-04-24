class Car:
    """
    Класс, описывающий автомобиль.
    """

    def __init__(self, vin: str, brand: str, model: str, year: int, price: float):

        if not vin or len(vin) < 5:
            raise ValueError("Ошибка: VIN номер должен содержать минимум 5 символов.")

        self.vin = vin.upper()
        self.brand = brand
        self.model = model

        # Проверка года (машина не может быть из будущего или слишком древней)
        if year < 1900 or year > 2030:
            raise ValueError("Ошибка: Некорректный год выпуска.")
        self.year = year


        if price < 0:
            raise ValueError("Ошибка: Цена не может быть отрицательной.")
        self.price = price

        self.status = "Доступна"  # Доступен, продан, на обслуживании

     #метод вывода
    def __str__(self):

        price_formatted = f"${self.price:,.2f}"
        return f"[{self.brand} {self.model}] ({self.year} г.) | VIN: {self.vin} | Цена: {price_formatted} | Статус: {self.status}"

