import json
import os
from storage.base_storage import BaseStorage


class JsonStorage(BaseStorage):
    """
    Реализация хранилища в виде JSON файлов.
    """
    def __init__(self, file_path):

        self.file_path = file_path

    def save(self, data):
        """
        Сохраняет список словарей в файл.
        """
        try:
            # Открываем файл на запись ('w'). Если файла нет, он создастся.
            # encoding='utf-8' нужен для корректной работы с русским текстом.
            # indent=4 делает файл красивым и читаемым (с отступами).
            with open(self.file_path, 'w', encoding='utf-8') as file:
                json.dump(data, file, ensure_ascii=False, indent=4)
        except Exception as e:
            print(f"Ошибка при сохранении данных в {self.file_path}: {e}")

    def load(self):
        """
        Загружает данные из файла.
        """
        # Если файла еще нет (первый запуск), возвращаем пустой список.
        if not os.path.exists(self.file_path):
            return []

        try:
            with open(self.file_path, 'r', encoding='utf-8') as file:
                # json.load превращает текст из файла обратно в Python-список
                data = json.load(file)
                return data
        except Exception as e:
            print(f"Ошибка при чтении данных из {self.file_path}: {e}")
            return []