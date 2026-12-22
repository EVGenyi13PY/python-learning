name = input("Как тебя зовут? ")
while True:
    try:
        birth_year = int(input("В каком году ты родился? "))
    except ValueError:
        print("Ошибка! Ввод текста недопустим. Введите цифры.")
        continue
    if birth_year < 1900:
        print("Люди не живут столько")
    elif birth_year > 2026:
        print("Вы еще не родились!")
    else:
        age = 2030 - birth_year
        print(f"{name}, вам будет {age} лет в 2030 году!")
        break