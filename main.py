# Простая регистрация и вход

users = {}

# Регистрация
def register():
    username = input("Придумай логин: ")
    if username in users:
        print("Такой пользователь уже есть!")
        return
    
    password = input("Придумай пароль: ")
    users[username] = password
    print("Регистрация прошла успешно!")

# Вход
def login():
    username = input("Введи логин: ")
    password = input("Введи пароль: ")
    
    if username in users and users[username] == password:
        print("Вход выполнен!")
    else:
        print("Неверный логин или пароль!")

# Меню
while True:
    print("\n1 - Регистрация")
    print("2 - Вход")
    print("3 - Выход")
    
    choice = input("Выбери: ")
    
    if choice == "1":
        register()
    elif choice == "2":
        login()
    elif choice == "3":
        print("Пока!")
        break
    else:
        print("Неверный выбор")