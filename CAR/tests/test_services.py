import unittest
import os
from storage.json_storage import JsonStorage
from services.car_sale_manager import CarSaleManager
from services.test_drive_manager import TestDriveManager
from services.car_info_manager import CarInfoManager
from services.service_manager import ServiceManager
from services.preparation_manager import PreparationManager


class TestCarSaleManager(unittest.TestCase):
    """Тесты для менеджера продаж"""

    def setUp(self):
        self.test_file = "test_sales_temp.json"
        storage = JsonStorage(self.test_file)
        self.manager = CarSaleManager(storage)

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_record_sale(self):
        """Проверка: запись о продаже создается корректно"""
        self.manager.record_sale("1HGBH41JXMN109186", 100, 1, 15000.00, "01.01.2026")

        sales = self.manager.get_all_sales()
        self.assertEqual(len(sales), 1)
        self.assertEqual(sales[0]['price'], 15000.00)
        self.assertEqual(sales[0]['status'], "оформлен")

    def test_calculate_revenue(self):
        """Проверка: правильность подсчета общей выручки"""
        self.manager.record_sale("VIN000000001", 1, 1, 1000.00, "01.01.2026")
        self.manager.record_sale("VIN000000002", 1, 1, 2000.00, "02.01.2026")
        self.manager.record_sale("VIN000000003", 1, 1, 3000.00, "03.01.2026")

        total = self.manager.get_total_revenue()
        self.assertEqual(total, 6000.00)

    def test_record_sale_invalid_price(self):
        """Проверка: нельзя продать за нулевую или отрицательную цену"""
        with self.assertRaises(ValueError):
            self.manager.record_sale("1HGBH41JXMN109186", 100, 1, 0, "01.01.2026")

        with self.assertRaises(ValueError):
            self.manager.record_sale("1HGBH41JXMN109186", 100, 1, -100, "01.01.2026")

    def test_record_sale_invalid_date(self):
        """Проверка: дата должна быть в правильном формате"""
        with self.assertRaises(ValueError):
            self.manager.record_sale("1HGBH41JXMN109186", 100, 1, 15000.00, "2026-01-01")

    def test_multiple_sales(self):
        """Проверка: множественные продажи"""
        self.manager.record_sale("VIN001", 100, 1, 10000.00, "01.01.2026")
        self.manager.record_sale("VIN002", 101, 1, 20000.00, "02.01.2026")
        self.manager.record_sale("VIN003", 102, 2, 30000.00, "03.01.2026")

        sales = self.manager.get_all_sales()
        self.assertEqual(len(sales), 3)


class TestTestDriveManager(unittest.TestCase):
    """Тесты для менеджера тест-драйвов"""

    def setUp(self):
        self.test_file = "test_td_temp.json"
        storage = JsonStorage(self.test_file)
        self.manager = TestDriveManager(storage)

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_schedule_test_drive(self):
        """Проверка: запись на тест-драйв создается"""
        self.manager.schedule_test_drive("1HGBH41JXMN109186", 100, "10.05.2026", "Клиент спешит")
        records = self.manager.get_all_records()

        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]['car_vin'], "1HGBH41JXMN109186")
        self.assertEqual(records[0]['status'], "запланирован")

    def test_update_status(self):
        """Проверка: изменение статуса тест-драйва"""
        self.manager.schedule_test_drive("1HGBH41JXMN109186", 101, "11.05.2026")
        result = self.manager.update_status(1, "завершён")

        self.assertTrue(result)
        records = self.manager.get_all_records()
        self.assertEqual(records[0]['status'], "завершён")

    def test_update_status_to_cancelled(self):
        """Проверка: отмена тест-драйва"""
        self.manager.schedule_test_drive("1HGBH41JXMN109186", 101, "11.05.2026")
        result = self.manager.update_status(1, "отменён")

        self.assertTrue(result)
        records = self.manager.get_all_records()
        self.assertEqual(records[0]['status'], "отменён")

    def test_update_nonexistent_record(self):
        """Проверка: изменение несуществующей записи"""
        result = self.manager.update_status(999, "завершён")
        self.assertFalse(result)

    def test_invalid_status(self):
        """Проверка: недопустимый статус"""
        self.manager.schedule_test_drive("1HGBH41JXMN109186", 101, "11.05.2026")
        with self.assertRaises(ValueError):
            self.manager.update_status(1, "неизвестный_статус")

    def test_multiple_test_drives(self):
        """Проверка: множественные записи на тест-драйв"""
        self.manager.schedule_test_drive("VIN001", 100, "10.05.2026")
        self.manager.schedule_test_drive("VIN002", 101, "11.05.2026")
        self.manager.schedule_test_drive("VIN003", 102, "12.05.2026")

        records = self.manager.get_all_records()
        self.assertEqual(len(records), 3)


class TestCarInfoManager(unittest.TestCase):
    """Тесты для менеджера информации о машинах"""

    def setUp(self):
        self.test_file = "test_cars_temp.json"
        storage = JsonStorage(self.test_file)
        self.manager = CarInfoManager(storage)

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_get_all_cars_empty(self):
        """Проверка: пустой список машин"""
        cars = self.manager.get_all_cars()
        self.assertEqual(len(cars), 0)

    def test_find_by_vin(self):
        """Проверка: поиск машины по VIN"""
        # Добавляем тестовые данные напрямую в хранилище
        test_cars = [
            {"vin": "1HGBH41JXMN109186", "brand": "Toyota", "model": "Camry", "year": 2020, "price": 25000.00,
             "status": "available"}
        ]
        self.manager.storage.save(test_cars)
        self.manager.cars = test_cars

        found = self.manager.find_by_vin("1HGBH41JXMN109186")
        self.assertIsNotNone(found)
        self.assertEqual(found['brand'], "Toyota")

    def test_find_by_vin_not_found(self):
        """Проверка: поиск несуществующей машины"""
        found = self.manager.find_by_vin("NOTEXIST")
        self.assertIsNone(found)



    def test_get_available_cars(self):
        """Проверка: получение только доступных машин"""
        test_cars = [
            {"vin": "VIN001", "brand": "Toyota", "model": "Camry", "year": 2020, "price": 25000.00,
             "status": "available"},
            {"vin": "VIN002", "brand": "Honda", "model": "Civic", "year": 2021, "price": 22000.00, "status": "sold"},
            {"vin": "VIN003", "brand": "Ford", "model": "Focus", "year": 2022, "price": 28000.00, "status": "available"}
        ]
        self.manager.storage.save(test_cars)
        self.manager.cars = test_cars

        available = self.manager.get_available_cars()
        self.assertEqual(len(available), 2)


class TestServiceManager(unittest.TestCase):
    """Тесты для менеджера сервисного обслуживания"""

    def setUp(self):
        self.test_file = "test_service_temp.json"
        storage = JsonStorage(self.test_file)
        self.manager = ServiceManager(storage)

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_create_service_record(self):
        """Проверка: создание записи в сервис"""
        self.manager.create_service_record("1HGBH41JXMN109186", 100, "Замена масла", "10.05.2026", 150.00)
        records = self.manager.get_all_records()

        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]['cost'], 150.00)
        self.assertEqual(records[0]['status'], "ожидает")

    def test_update_status(self):
        """Проверка: изменение статуса заявки"""
        self.manager.create_service_record("1HGBH41JXMN109186", 100, "Замена масла", "10.05.2026", 150.00)
        result = self.manager.update_status(1, "в работе")

        self.assertTrue(result)
        records = self.manager.get_all_records()
        self.assertEqual(records[0]['status'], "в работе")

    def test_invalid_cost(self):
        """Проверка: отрицательная стоимость"""
        with self.assertRaises(ValueError):
            self.manager.create_service_record("1HGBH41JXMN109186", 100, "Замена масла", "10.05.2026", -50.00)


class TestPreparationManager(unittest.TestCase):
    """Тесты для менеджера подготовки автомобилей"""

    def setUp(self):
        self.test_file = "test_prep_temp.json"
        storage = JsonStorage(self.test_file)
        self.manager = PreparationManager(storage)

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_start_preparation(self):
        """Проверка: начало подготовки"""
        steps = ["Мойка", "Полировка", "Проверка"]
        self.manager.start_preparation("1HGBH41JXMN109186", "10.05.2026", steps)
        preps = self.manager.get_all_preparations()

        self.assertEqual(len(preps), 1)
        self.assertEqual(preps[0]['status'], "готовится")
        self.assertEqual(len(preps[0]['steps']), 3)

    def test_complete_step(self):
        """Проверка: завершение этапа подготовки"""
        steps = ["Мойка", "Полировка"]
        self.manager.start_preparation("1HGBH41JXMN109186", "10.05.2026", steps)

        # Завершаем первый этап
        result1 = self.manager.complete_step(1)
        self.assertTrue(result1)

        # Завершаем второй этап (последний)
        result2 = self.manager.complete_step(1)
        self.assertTrue(result2)

        preps = self.manager.get_all_preparations()
        self.assertEqual(preps[0]['status'], "готово")

    def test_complete_nonexistent_preparation(self):
        """Проверка: завершение несуществующей подготовки"""
        result = self.manager.complete_step(999)
        self.assertFalse(result)


if __name__ == '__main__':
    unittest.main()