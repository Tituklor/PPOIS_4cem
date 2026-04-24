class BaseStorage:

    def save(self, data):
        """
        Метод для сохранения данных.
        :param data: Данные для сохранения (обычно список словарей).
        """
        raise NotImplementedError("Метод save должен быть реализован в дочернем классе")

    def load(self):
        """
        Метод для загрузки данных.
        :return: Загруженные данные.
        """
        raise NotImplementedError("Метод load должен быть реализован в дочернем классе")