class Client:

    # Счетчик для присвоения ID
    _counter = 100

    def __init__(self, name: str, phone: str, email: str):

        if not name or len(name) < 2:
            raise ValueError("Ошибка: Имя клиента должно быть длиннее 1 символа.")
        self.name = name


        clean_phone = phone.replace(" ", "").replace("-", "")
        if not clean_phone.isdigit() or len(clean_phone) < 5:
            raise ValueError("Ошибка: Некорректный номер телефона.")
        self.phone = phone



        if not email or "@" not in email or "." not in email:
            raise ValueError("Ошибка: Некорректный формат email (должен содержать '@' и точку).")

        #  точка должна быть ПОСЛЕ собачки
        at_index = email.find("@")
        dot_index = email.find(".")


        if dot_index == -1 or dot_index < at_index + 2:
            raise ValueError("Ошибка: В email должна быть точка после знака @ (например, mail@domain.com).")

        self.email = email


        self.id = Client._counter
        Client._counter += 1  # Увеличиваем счетчик для следующего клиента

    def __str__(self):
        return f"Клиент #{self.id}: {self.name} (Тел: {self.phone}, Email: {self.email})"


