import random
import time

users = {}
flashcards = {}

def right_password(password):
    if len(password) < 5:
        return 'Пароль слишком маленький'
    for a in password:
        if not (a.isalpha() or a.isdigit()):
            return False
    return True

def register():
    print('РЕГИСТРАЦИЯ')
    while True:
        username = input('Введите имя пользователя:')
        if username in users:
            print('Имя уже занято попробуйте другое имя')
            continue
        password = input('Введите пароль:')
        if not right_password(password):
            print('Пароль должен быть не короче 5 символов и содержать только латинские буквы и цифры')
            continue
        users[username] = password
        flashcards[username] = []
        print('Регистрация прошла успешно')
        return username

def login():
    print('ВХОД')
    username = input('Введите имя пользователя:')
    password = input('Введите пароль аккаунта:')
    if username in users and users[username] == password:
        print('Вход выполнен успешно')
        return username
    else:
        print('Неверные имя или пароль')
        return None

def add_flashcards(username):
    print("ДОБАВИТЬ КАРТОЧКУ")
    question = input("Вопрос: ")
    answer = input("Ответ: ")
    flashcards[username].append((question, answer))
    print("Карточка добавлена.")

def check_flachcards(username):
    print("ПОКАЗ КАРТОЧЕК")
    if not flashcards[username]:
        print("Карточек пока нет.")
        return
    question, answer = random.choice(flashcards[username])
    print("Вопрос:", question)
    input("Нажмите Enter, чтобы показать ответ...")
    print("Ответ:", answer)

def quiz(username):
    print("ВИКТОРИНА")
    if not flashcards[username]:
        print("Нет карточек.")
        return
    score = 0
    for i in range(3):
        question, answer = random.choice(flashcards[username])
        print(f"\nВопрос {i + 1}: {question}")
        start = time.time()
        user_answer = input("Ваш ответ (30 сек): ")
        elapsed = time.time() - start
        if elapsed > 30:
            print("Время вышло!")
            continue
        if user_answer.strip().lower() == answer.strip().lower():
            print("Верно!")
            score += 1
        else:
            print("Неверно.")
    print(f"\nРезультат: {score} из 3")

def main_menu(username):
    while True:
        print(f"\nПривет, {username}!")
        print("1. Добавить карточку")
        print("2. Повтор карточек")
        print("3. Викторина")
        print("0. Выйти")
        choice = input("Выбор: ")
        if choice == '1':
            add_flashcards(username)
        elif choice == '2':
            check_flachcards(username)
        elif choice == '3':
            quiz(username)
        elif choice == '0':
            print("Выход...")
            break

def main():
    print("Учебное приложение")
    while True:
        print("\n1. Зарегистрироваться")
        print("2. Войти")
        print("0. Выйти")
        choice = input("Выбор: ")
        if choice == '1':
            user = register()
            main_menu(user)
        elif choice == '2':
            user = login()
            if user:
                main_menu(user)
        elif choice == '0':
            print("До свидания!")
            break

if __name__ == "__main__":
    main()