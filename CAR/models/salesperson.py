class Salesperson:
    """
    Класс, описывающий продавца в салоне.
    """
    _counter = 1

    def __init__(self, name: str):
        if not name:
            raise ValueError("Ошибка: Имя продавца не может быть пустым.")

        self.name = name
        self.id = Salesperson._counter
        Salesperson._counter += 1

    def __str__(self):
        return f"Продавец #{self.id}: {self.name}"


