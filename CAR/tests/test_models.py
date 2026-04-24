import unittest
from models.car import Car
from models.client import Client
from models.salesperson import Salesperson
from models.showroom import Showroom
from models.test_drive import TestDrive
from models.service import ServiceRecord



class TestCarModel(unittest.TestCase):
    """Тесты для класса Car (Автомобиль)"""

    def test_valid_car_creation(self):
        """Проверка: создание валидной машины"""
        car = Car("1HGBH41JXMN109186", "Toyota", "Camry", 2020, 25000.00)
        self.assertEqual(car.vin, "1HGBH41JXMN109186")
        self.assertEqual(car.brand, "Toyota")
        self.assertEqual(car.price, 25000.00)
        self.assertEqual(car.status, "Доступна")

    def test_invalid_price_negative(self):
        """Проверка: цена не может быть отрицательной"""
        with self.assertRaises(ValueError):
            Car("VIN123456", "Ford", "Focus", 2019, -100.00)



    def test_invalid_year_future(self):
        """Проверка: год не может быть из будущего"""
        with self.assertRaises(ValueError):
            Car("VIN123456", "BMW", "X5", 2050, 50000.00)

    def test_invalid_year_too_old(self):
        """Проверка: год не может быть слишком старым"""
        with self.assertRaises(ValueError):
            Car("VIN123456", "Ford", "Model T", 1899, 10000.00)



    def test_invalid_vin_empty(self):
        """Проверка: VIN не может быть пустым"""
        with self.assertRaises(ValueError):
            Car("", "Toyota", "Camry", 2020, 25000.00)

    def test_car_str_representation(self):
        """Проверка: строковое представление машины"""
        car = Car("1HGBH41JXMN109186", "Toyota", "Camry", 2020, 25000.00)
        car_str = str(car)
        self.assertIn("Toyota", car_str)
        self.assertIn("Camry", car_str)
        self.assertIn("$25,000.00", car_str)


class TestClientModel(unittest.TestCase):
    """Тесты для класса Client (Клиент)"""

    def test_valid_client_creation(self):
        """Проверка: создание валидного клиента"""
        client = Client("Иван Иванов", "375291234567", "ivan@mail.ru")
        self.assertEqual(client.name, "Иван Иванов")
        self.assertEqual(client.phone, "375291234567")
        self.assertIsNotNone(client.id)

    def test_client_auto_increment_id(self):
        """Проверка: автоматическое увеличение ID"""
        client1 = Client("Иван Иванов", "375291234567", "ivan@mail.ru")
        client2 = Client("Петр Петров", "375297654321", "petr@mail.ru")
        self.assertEqual(client2.id, client1.id + 1)

    def test_invalid_email_no_at(self):
        """Проверка: email должен содержать @"""
        with self.assertRaises(ValueError):
            Client("Петр", "375291234567", "bad_email_format")

    def test_invalid_email_no_dot(self):
        """Проверка: email должен содержать точку"""
        with self.assertRaises(ValueError):
            Client("Петр", "375291234567", "petr@mailru")

    def test_invalid_phone_letters(self):
        """Проверка: телефон не должен содержать буквы"""
        with self.assertRaises(ValueError):
            Client("Анна", "abcde", "anna@mail.ru")

    def test_invalid_phone_too_short(self):
        """Проверка: телефон не может быть слишком коротким"""
        with self.assertRaises(ValueError):
            Client("Анна", "1234", "anna@mail.ru")

    def test_invalid_name_empty(self):
        """Проверка: имя не может быть пустым"""
        with self.assertRaises(ValueError):
            Client("", "375291234567", "test@mail.ru")

    def test_invalid_name_too_short(self):
        """Проверка: имя должно быть минимум 2 символа"""
        with self.assertRaises(ValueError):
            Client("А", "375291234567", "test@mail.ru")

    def test_client_str_representation(self):
        """Проверка: строковое представление клиента"""
        client = Client("Иван Иванов", "375291234567", "ivan@mail.ru")
        client_str = str(client)
        self.assertIn("Иван Иванов", client_str)
        self.assertIn("375291234567", client_str)


class TestSalespersonModel(unittest.TestCase):
    """Тесты для класса Salesperson (Продавец)"""

    def test_valid_salesperson_creation(self):
        """Проверка: создание валидного продавца"""
        seller = Salesperson("Алексей Смирнов")
        self.assertEqual(seller.name, "Алексей Смирнов")
        self.assertIsNotNone(seller.id)

    def test_salesperson_auto_increment_id(self):
        """Проверка: автоматическое увеличение ID"""
        seller1 = Salesperson("Алексей Смирнов")
        seller2 = Salesperson("Мария Петрова")
        self.assertEqual(seller2.id, seller1.id + 1)

    def test_invalid_name_empty(self):
        """Проверка: имя продавца не может быть пустым"""
        with self.assertRaises(ValueError):
            Salesperson("")

    def test_salesperson_str_representation(self):
        """Проверка: строковое представление продавца"""
        seller = Salesperson("Алексей Смирнов")
        seller_str = str(seller)
        self.assertIn("Алексей Смирнов", seller_str)


class TestShowroomModel(unittest.TestCase):
    """Тесты для класса Showroom (Выставочный зал)"""

    def test_valid_showroom_creation(self):
        """Проверка: создание валидного выставочного зала"""
        showroom = Showroom("Автосалон Центр", 10)
        self.assertEqual(showroom.name, "Автосалон Центр")
        self.assertEqual(showroom.capacity, 10)
        self.assertEqual(len(showroom.cars), 0)

    def test_add_car(self):
        """Проверка: добавление машины в салон"""
        showroom = Showroom("Автосалон Центр", 10)
        car = Car("1HGBH41JXMN109186", "Toyota", "Camry", 2020, 25000.00)
        result = showroom.add_car(car)
        self.assertTrue(result)
        self.assertEqual(len(showroom.cars), 1)

    def test_add_car_duplicate_vin(self):
        """Проверка: нельзя добавить машину с таким же VIN"""
        showroom = Showroom("Автосалон Центр", 10)
        car1 = Car("1HGBH41JXMN109186", "Toyota", "Camry", 2020, 25000.00)
        car2 = Car("1HGBH41JXMN109186", "Toyota", "Corolla", 2021, 20000.00)
        showroom.add_car(car1)
        result = showroom.add_car(car2)
        self.assertFalse(result)
        self.assertEqual(len(showroom.cars), 1)

    def test_showroom_capacity(self):
        """Проверка: ограничение вместимости салона"""
        showroom = Showroom("Малый салон", 2)
        car1 = Car("VIN00001", "Toyota", "Camry", 2020, 25000.00)
        car2 = Car("VIN00002", "Honda", "Civic", 2021, 22000.00)
        car3 = Car("VIN00003", "Ford", "Focus", 2019, 18000.00)

        showroom.add_car(car1)
        showroom.add_car(car2)
        result = showroom.add_car(car3)

        self.assertFalse(result)
        self.assertEqual(len(showroom.cars), 2)

    def test_find_car_by_vin(self):
        """Проверка: поиск машины по VIN"""
        showroom = Showroom("Автосалон Центр", 10)
        car = Car("1HGBH41JXMN109186", "Toyota", "Camry", 2020, 25000.00)
        showroom.add_car(car)

        found_car = showroom.find_car_by_vin("1HGBH41JXMN109186")
        self.assertIsNotNone(found_car)
        self.assertEqual(found_car.vin, "1HGBH41JXMN109186")

    def test_find_car_by_vin_not_found(self):
        """Проверка: поиск несуществующей машины"""
        showroom = Showroom("Автосалон Центр", 10)
        found_car = showroom.find_car_by_vin("NOTEXIST")
        self.assertIsNone(found_car)




class TestTestDriveModel(unittest.TestCase):
    """Тесты для класса TestDrive (Тест-драйв)"""

    def test_valid_testdrive_creation(self):
        """Проверка: создание валидной записи на тест-драйв"""
        td = TestDrive(100, "1HGBH41JXMN109186", "10.05.2026", "Клиент спешит")
        self.assertEqual(td.client_id, 100)
        self.assertEqual(td.car_vin, "1HGBH41JXMN109186")
        self.assertEqual(td.date, "10.05.2026")
        self.assertEqual(td.status, "запланирован")

    def test_invalid_date_format(self):
        """Проверка: дата должна быть в формате ДД.ММ.ГГГГ"""
        with self.assertRaises(ValueError):
            TestDrive(100, "1HGBH41JXMN109186", "2026-05-10")

    def test_invalid_date_nonexistent(self):
        """Проверка: несуществующая дата"""
        with self.assertRaises(ValueError):
            TestDrive(100, "1HGBH41JXMN109186", "31.02.2026")

    def test_invalid_client_id(self):
        """Проверка: ID клиента должен быть положительным"""
        with self.assertRaises(ValueError):
            TestDrive(0, "1HGBH41JXMN109186", "10.05.2026")

    def test_invalid_vin_short(self):
        """Проверка: VIN должен быть минимум 5 символов"""
        with self.assertRaises(ValueError):
            TestDrive(100, "ABC", "10.05.2026")


class TestServiceRecordModel(unittest.TestCase):
    """Тесты для класса ServiceRecord (Запись в сервис)"""

    def test_valid_service_creation(self):
        """Проверка: создание валидной записи в сервис"""
        srv = ServiceRecord("1HGBH41JXMN109186", 100, "Замена масла", "10.05.2026", 150.00)
        self.assertEqual(srv.car_vin, "1HGBH41JXMN109186")
        self.assertEqual(srv.description, "Замена масла")
        self.assertEqual(srv.cost, 150.00)
        self.assertEqual(srv.status, "pending")

    def test_invalid_cost_negative(self):
        """Проверка: стоимость не может быть отрицательной"""
        with self.assertRaises(ValueError):
            ServiceRecord("1HGBH41JXMN109186", 100, "Замена масла", "10.05.2026", -50.00)

    def test_invalid_description_short(self):
        """Проверка: описание должно быть минимум 3 символа"""
        with self.assertRaises(ValueError):
            ServiceRecord("1HGBH41JXMN109186", 100, "ОК", "10.05.2026", 150.00)


class TestDocumentationModel(unittest.TestCase):
    """Тесты для класса Documentation (Документация)"""





if __name__ == '__main__':
    unittest.main()