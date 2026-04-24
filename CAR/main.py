import os
import re
from datetime import datetime

# Импорт хранилища
from storage.json_storage import JsonStorage

# Импорт моделей
from models.client import Client
from models.salesperson import Salesperson

# Импорт менеджеров
from services.car_info_manager import CarInfoManager
from services.car_sale_manager import CarSaleManager
from services.test_drive_manager import TestDriveManager
from services.service_manager import ServiceManager
from services.preparation_manager import PreparationManager

# Импорт исключений
from exceptions import DealershipError

# Словарь для перевода статусов (если вдруг в базе останутся старые английские слова)
STATUS_TRANSLATIONS = {
    "available": "доступен",
    "sold": "продан",
    "reserved": "забронирован",
    "in_service": "в сервисе"
}


def get_status_ru(status: str) -> str:
    """Возвращает статус на русском языке."""
    return STATUS_TRANSLATIONS.get(status, status)


def print_menu() -> None:
    """Выводит список доступных команд."""
    print("\n===  АВТОСАЛОН  ===")
    print(" Люди:")
    print("  clients          - Список клиентов")
    print("  clients add      - Добавить клиента")
    print("  sellers          - Список продавцов")
    print("  sellers add      - Добавить продавца")
    print("\n Автомобили:")
    print("  cars             - Список машин в салоне")
    print("  cars add         - Добавить машину")
    print("  sell             - Продать машину")
    print("\n Сервис и Тест-драйв:")
    print("  testdrives       - Список записей на тест-драйв")
    print("  testdrive        - Запись на тест-драйв")
    print("  testdrive status       - Замена статуса тест-драйва")
    print("  services         - Список заявок в сервис")
    print("  service          - Запись в сервис")
    print("  service status         - Замена статуса работ")
    print("  preps             - Список записей о подготовке авто к продаже")
    print("  prep             - Подготовка авто к продаже")
    print("\n История операций:")
    print("  sales            - История продаж")
    print("\n Прочее:")
    print("  help             - Помощь")
    print("  exit             - Выход")
    print("=" * 25)


def get_valid_date() -> str:
    """Запрашивает и проверяет дату в формате ДД.ММ.ГГГГ."""
    while True:
        date_str = input("Введите дату (ДД.ММ.ГГГГ): ").strip()
        if re.match(r"^\d{2}\.\d{2}\.\d{4}$", date_str):
            try:
                datetime.strptime(date_str, "%d.%m.%Y")
                return date_str
            except ValueError:
                print(" Ошибка: Такой даты не существует.")
        else:
            print(" Ошибка: Неверный формат. Используйте ДД.ММ.ГГГГ.")


def get_positive_float(prompt: str) -> float:
    """Запрашивает положительное число."""
    while True:
        try:
            val = float(input(prompt).strip().replace(",", "."))
            if val > 0:
                return val
            print(" Ошибка: Значение должно быть больше 0.")
        except ValueError:
            print(" Ошибка: Введите корректное число.")


def get_int(prompt: str) -> int:
    """Запрашивает целое число."""
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print(" Ошибка: Введите целое число.")


def main() -> None:
    """Основная функция программы."""
    data_dir = "data"
    os.makedirs(data_dir, exist_ok=True)

    # Инициализация хранилищ
    cars_storage = JsonStorage(os.path.join(data_dir, "cars.json"))
    sales_storage = JsonStorage(os.path.join(data_dir, "sales.json"))
    clients_storage = JsonStorage(os.path.join(data_dir, "clients.json"))
    sellers_storage = JsonStorage(os.path.join(data_dir, "sellers.json"))
    test_drive_storage = JsonStorage(os.path.join(data_dir, "test_drives.json"))
    service_storage = JsonStorage(os.path.join(data_dir, "services.json"))
    prep_storage = JsonStorage(os.path.join(data_dir, "preparations.json"))

    # Инициализация менеджеров
    car_info = CarInfoManager(cars_storage)
    car_sale = CarSaleManager(sales_storage)
    test_drive = TestDriveManager(test_drive_storage)
    service_mgr = ServiceManager(service_storage)
    prep_mgr = PreparationManager(prep_storage)

    print(" Система запущена. Введите 'help' для списка команд.")
    print_menu()

    while True:
        try:
            user_input = input("\n> ").strip().lower()
            if not user_input:
                continue

            parts = user_input.split()
            command = parts[0]
            args = parts[1:]

            if command == "exit":
                print(" До свидания!")
                break

            elif command == "help":
                print_menu()

            # --- КЛИЕНТЫ ---
            elif command == "clients":
                all_clients = clients_storage.load()
                if not args:
                    if not all_clients:
                        print(" Список клиентов пуст.")
                    else:
                        print("\n Клиенты:")
                        print(f"{'ID':<5} | {'Имя':<20} | {'Телефон':<15}")
                        print("-" * 45)
                        for c in all_clients:
                            print(f"{c['id']:<5} | {c['name']:<20} | {c['phone']:<15}")
                elif args[0] == "add":
                    print("\n Регистрация нового клиента:")
                    name = input("Имя: ").strip()
                    phone = input("Телефон: ").strip()
                    email = input("Email: ").strip()
                    try:
                        new_client = Client(name, phone, email)
                        next_id = len(all_clients) + 1
                        if all_clients:
                            next_id = max(c["id"] for c in all_clients) + 1
                        client_dict = {"id": next_id, "name": new_client.name, "phone": new_client.phone, "email": new_client.email}
                        all_clients.append(client_dict)
                        clients_storage.save(all_clients)
                        print(f" Клиент '{name}' успешно добавлен! ID: {next_id}")
                    except ValueError as e:
                        print(f" {e}")

            # --- ПРОДАВЦЫ ---
            elif command == "sellers":
                all_sellers = sellers_storage.load()
                if not args:
                    if not all_sellers:
                        print(" Список продавцов пуст.")
                    else:
                        print("\n Продавцы:")
                        print(f"{'ID':<5} | {'Имя':<30}")
                        print("-" * 40)
                        for s in all_sellers:
                            print(f"{s['id']:<5} | {s['name']:<30}")
                elif args[0] == "add":
                    print("\n Регистрация нового продавца:")
                    name = input("Имя: ").strip()
                    try:
                        new_seller = Salesperson(name)
                        next_id = len(all_sellers) + 1
                        if all_sellers:
                            next_id = max(s["id"] for s in all_sellers) + 1
                        seller_dict = {"id": next_id, "name": new_seller.name}
                        all_sellers.append(seller_dict)
                        sellers_storage.save(all_sellers)
                        print(f" Продавец '{name}' успешно добавлен! ID: {next_id}")
                    except ValueError as e:
                        print(f"Ошибка {e}")

            # --- МАШИНЫ ---
            elif command == "cars":
                if not args:
                    cars = car_info.get_all_cars()
                    if not cars:
                        print(" В салоне пока нет машин.")
                    else:
                        print(f"\n Список автомобилей ({len(cars)} шт.):")
                        print(f"{'VIN':<10} | {'Марка':<10} | {'Модель':<12} | {'Год':<4} | {'Цена':<12} | {'Статус'}")
                        print("-" * 75)
                        for car in cars:
                            price = f"${car['price']:,.2f}"
                            # Переводим статус на русский при выводе
                            status_ru = get_status_ru(car['status'])
                            print(f"{car['vin']:<10} | {car['brand']:<10} | {car['model']:<12} | {car['year']:<4} | {price:<12} | {status_ru}")
                elif args[0] == "add":
                    print("\n Добавление нового автомобиля:")
                    vin = input("VIN номер: ").strip().upper()
                    if len(vin) < 5:
                        print(" VIN должен быть не короче 5 символов.")
                        continue
                    if car_info.find_by_vin(vin):
                        print(" Машина с таким VIN уже существует.")
                        continue

                    brand = input("Марка: ").strip().title()
                    model = input("Модель: ").strip().title()
                    year = get_int("Год выпуска: ")

                    # ПРОВЕРКА ГОДА (ИСПРАВЛЕНИЕ)
                    if year < 1950 or year > 2027:
                        print(" Ошибка: Год выпуска должен быть от 1950 до 2027.")
                        continue

                    price = get_positive_float("Цена ($): ")

                    # Статус сразу на русском
                    new_car = {
                        "vin": vin, "brand": brand, "model": model,
                        "year": year, "price": price, "status": "доступен"
                    }
                    all_cars = car_info.get_all_cars()
                    all_cars.append(new_car)
                    cars_storage.save(all_cars)
                    car_info.cars = all_cars
                    print(f" Автомобиль {brand} {model} успешно добавлен!")
                else:
                    print(" Неизвестная подкоманда. Используйте 'cars' или 'cars add'.")

            # --- ИСТОРИЯ ПРОДАЖ ---
            elif command == "sales":
                sales_list = car_sale.get_all_sales()
                if not sales_list:
                    print("Истории продаж пока нет.")
                else:
                    print(f"\n История продаж ({len(sales_list)} шт.):")
                    print(f"{'ID':<4} | {'VIN':<10} | {'Клиент ID':<10} | {'Дата':<10} | {'Сумма ($)':<14}")
                    print("-" * 55)
                    for s in sales_list:
                        price = f"${s['price']:,.2f}"
                        print(f"{s['id']:<4} | {s['car_vin']:<10} | {s['client_id']:<10} | {s['date']:<10} | {price:<14}")

            # --- ПРОДАЖА ---
            elif command == "sell":
                print("\n Оформление продажи:")
                vin = input("VIN автомобиля: ").strip().upper()
                car = car_info.find_by_vin(vin)
                if not car:
                    print(" Автомобиль не найден.")
                    continue
                # Проверка статуса на русском
                if car["status"] != "доступен":
                    print(f" Автомобиль имеет статус '{car['status']}' и не может быть продан.")
                    continue

                client_id = get_int("ID клиента: ")
                all_clients = clients_storage.load()
                if not any(c["id"] == client_id for c in all_clients):
                    print(" Клиент с таким ID не найден.")
                    continue

                salesperson_id = get_int("ID продавца: ")
                all_sellers = sellers_storage.load()
                if not any(s["id"] == salesperson_id for s in all_sellers):
                    print(" Продавец с таким ID не найден.")
                    continue

                price = get_positive_float("Итоговая цена сделки ($): ")
                date = get_valid_date()

                try:
                    car_sale.record_sale(vin, client_id, salesperson_id, price, date)
                    # Меняем статус на русский
                    car["status"] = "продан"
                    cars_storage.save(car_info.get_all_cars())
                    car_info.cars = car_info.get_all_cars()
                except ValueError as e:
                    print(f"Ошибка {e}")

            # --- ТЕСТ-ДРАЙВЫ ---
            elif command == "testdrives":
                td_list = test_drive.get_all_records()
                if not td_list:
                    print(" Записей на тест-драйв нет.")
                else:
                    print(f"\n Записи на тест-драйв ({len(td_list)} шт.):")
                    print(f"{'ID':<4} | {'VIN':<10} | {'Клиент':<7} | {'Дата':<10} | {'Статус'}")
                    print("-" * 50)
                    for td in td_list:
                        print(f"{td['id']:<4} | {td['car_vin']:<10} | {td['client_id']:<7} | {td['date']:<10} | {td['status']}")

            elif command == "testdrive":
                if not args:
                    print("\n Запись на тест-драйв:")
                    vin = input("VIN автомобиля: ").strip().upper()
                    car_check = car_info.find_by_vin(vin)
                    if not car_check:
                        print(" Автомобиль не найден.")
                        continue
                    if car_check["status"] != "доступен":
                         print(f"!!! Автомобиль недоступен (статус: {car_check['status']}).")
                         continue

                    client_id = get_int("ID клиента: ")
                    date = get_valid_date()
                    try:
                        test_drive.schedule_test_drive(vin, client_id, date)
                    except ValueError as e:
                        print(f"Ошибка {e}")
                elif args[0] == "status":
                    print("\n Изменение статуса тест-драйва:")
                    record_id = get_int("ID записи: ")
                    new_status = input("Новый статус (завершён / отменён): ").strip().lower()
                    try:
                        test_drive.update_status(record_id, new_status)
                    except ValueError as e:
                        print(f"Ошибка {e}")

            # --- СЕРВИС ---
            elif command == "services":
                svc_list = service_mgr.get_all_records()
                if not svc_list:
                    print(" Записей в сервисе нет.")
                else:
                    print(f"\n Заявки в сервис ({len(svc_list)} шт.):")
                    print(f"{'ID':<4} | {'VIN':<10} | {'Описание':<20} | {'Стоимость':<12} | {'Статус'}")
                    print("-" * 65)
                    for svc in svc_list:
                        cost = f"${svc['cost']:,.2f}"
                        desc = (svc['description'][:17] + "...") if len(svc['description']) > 20 else svc['description']
                        print(f"{svc['id']:<4} | {svc['car_vin']:<10} | {desc:<20} | {cost:<12} | {svc['status']}")

            elif command == "service":
                if not args:
                    print("\n Запись в сервис:")
                    vin = input("VIN автомобиля: ").strip().upper()
                    client_id = get_int("ID клиента: ")
                    description = input("Описание работ: ").strip()
                    date = get_valid_date()
                    cost = get_positive_float("Стоимость работ ($): ")
                    try:
                        service_mgr.create_service_record(vin, client_id, description, date, cost)
                    except ValueError as e:
                        print(f"Ошибка {e}")
                elif args[0] == "status":
                    print("\n🔄 Изменение статуса заявки в сервис:")
                    record_id = get_int("ID заявки: ")
                    new_status = input("Новый статус (в работе / завершён): ").strip().lower()
                    try:
                        service_mgr.update_status(record_id, new_status)
                    except ValueError as e:
                        print(f"Ошибка {e}")

            # --- ПРОСМОТР ПОДГОТОВОК  ---
            elif command == "preps":
                prep_list = prep_mgr.get_all_preparations()
                if not prep_list:
                    print(" Записей о подготовке нет.")
                else:
                    print(f"\n🛠 Записи о подготовке ({len(prep_list)} шт.):")
                    print(f"{'ID':<4} | {'VIN':<10} | {'Дата':<10} | {'Этап':<8} | {'Статус'}")
                    print("-" * 55)
                    for p in prep_list:
                        current = p["current_step_index"]
                        total = len(p["steps"])
                        # Показываем текущий этап (например, "1/3")
                        step_info = f"{min(current + 1, total)}/{total}" if p["status"] != "готово" else f"{total}/{total}"
                        print(f"{p['id']:<4} | {p['car_vin']:<10} | {p['date']:<10} | {step_info:<8} | {p['status']}")
            # --- ПОДГОТОВКА ---
            elif command == "prep":
                if not args:
                    print("\n🛠 Начало подготовки автомобиля:")
                    vin = input("VIN автомобиля: ").strip().upper()
                    date = get_valid_date()
                    steps_input = input("Этапы (через запятую): ").strip()
                    steps = [s.strip() for s in steps_input.split(",") if s.strip()]
                    if not steps:
                        print("!! Укажите хотя бы один этап.")
                        continue
                    try:
                        prep_mgr.start_preparation(vin, date, steps)
                    except ValueError as e:
                        print(f"Ошибка {e}")
                elif args[0] == "step":
                    print("\n Отметка этапа подготовки:")
                    prep_id = get_int("ID записи подготовки: ")
                    try:
                        prep_mgr.complete_step(prep_id)
                    except ValueError as e:
                        print(f"Ошибка {e}")

            else:
                print(" Неизвестная команда. Введите 'help' для справки.")

        except DealershipError as e:
            print(f"!! {e}")
        except KeyboardInterrupt:
            print("\n Прервано пользователем.")
            break
        except Exception as e:
            print(f" Произошла ошибка: {e}")


if __name__ == "__main__":
    main()