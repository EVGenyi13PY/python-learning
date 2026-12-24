contacts = {}
menu_text = """
Телефонный справочник:
1 - Добавить контакт
2 - Найти контакт
3 - Показать все контакты
4 - Выход
Введите значение: """

while True:
    menu_input = input(menu_text)
    if menu_input == "1":
        name_input = input("Введите имя: ")
        phone_input = input("Введите номер телефона: ")
        contacts[name_input] = phone_input
    elif menu_input == "2":
        search_input = input("Введите имя для поиска: ")
        if search_input in contacts:
            print(f"Номер телефона {search_input}: {contacts[search_input]}")
        else:
            print("Контакт не найден.")
    elif menu_input == "3":
        if not contacts:
            print("Справочник пуст.")
        else:
            for name, phone in contacts.items():
                print(f"{name}: {phone}")
    elif menu_input == "4":
        break
    else:
        print("Неизвестная команда, введите 1, 2, 3 или 4")

