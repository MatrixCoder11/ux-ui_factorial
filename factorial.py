import math
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

# Функція для обчислення факторіалу
def calculate_factorial(n):
    if n == 0 or n == 1:
        return 1
    fact = 1
    for i in range(2, n + 1):
        fact *= i
        if fact > sys.maxsize:  # Перевірка на переповнення
            return -1
    return fact

# Функція для обчислення степеня
def calculate_power(a, b):
    return math.pow(a, b)

# Функція для очищення екрану консолі
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

# Функція для відображення теоретичного матеріалу по факторіалу
def show_factorial_theory():
    clear_screen()
    print("Теоретичний матеріал: Факторіал")
    print("Факторіал числа n (позначається n!) - це добуток усіх натуральних чисел від 1 до n.")
    print("Формула: n! = 1 * 2 * 3 * ... * n")
    print("Наприклад: 5! = 120")
    print("Факторіал визначений тільки для невід'ємних цілих чисел. 0! = 1.")
    print("\nНатисніть Enter, щоб повернутися...")
    input()

# Функція для відображення теоретичного матеріалу по степеню
def show_power_theory():
    clear_screen()
    print("Теоретичний матеріал: Степінь числа")
    print("Степінь числа a^b - це число a, помножене на себе b разів.")
    print("Формула: a^b = a * a * ... * a (b разів)")
    print("Якщо b = 0, a^0 = 1 (для a != 0).")
    print("Якщо b від'ємне, результат - дріб (1 / a^|b|).")
    print("Наприклад: 2^3 = 8, 2^-2 = 0.25")
    print("\nНатисніть Enter, щоб повернутися...")
    input()

# Підменю для теоретичного матеріалу
def theoretical_menu():
    while True:
        clear_screen()
        print("Теоретичний матеріал")
        print("1. Факторіал")
        print("2. Степінь числа")
        print("3. Назад до головного меню")
        try:
            choice = int(input("Введіть номер (1-3): "))
            if choice == 1:
                show_factorial_theory()
            elif choice == 2:
                show_power_theory()
            elif choice == 3:
                return
            else:
                print("Невірний вибір. Спробуйте ще раз.")
        except ValueError:
            print("Невірний вибір. Спробуйте ще раз.")

# Функція для відображення інформації про автора
def show_author_info():
    clear_screen()
    print("Інформація про автора")
    print("Автор: Яворський Максим Юрійович")
    print("Група: ПД-25")
    print("Університет: Державний університет інформаційно-комунікаційних технологій")
    print("Дата створення: 2025")
    print("\nНатисніть Enter, щоб повернутися...")
    input()

# Підменю для обчислення факторіалу (дозволяє повтор)
def factorial_menu():
    while True:
        clear_screen()
        print("Обчислення факторіалу")
        try:
            n = int(input("Введіть невід'ємне ціле число n (0-20, бо більше - переповнення): "))
            if n < 0 or n > 20:
                print("Помилка: n повинно бути невід'ємним цілим числом від 0 до 20.")
            else:
                result = calculate_factorial(n)
                if result == -1:
                    print("Результат: Переповнення! Факторіал надто великий.")
                else:
                    print(f"Результат: {n}! = {result}")
        except ValueError:
            print("Помилка: n повинно бути цілим числом.")
        
        repeat = input("Бажаєте обчислити інший факторіал? (т/н): ").lower()
        if repeat != 'т':
            break

# Підменю для обчислення степеня (дозволяє повтор)
def power_menu():
    while True:
        clear_screen()
        print("Обчислення степеня числа")
        try:
            a = float(input("Введіть основу a (дійсне число): "))
            b = int(input("Введіть показник b (ціле число): "))
            if a == 0 and b <= 0:
                print("Помилка: 0^0 або 0^від'ємне не визначено.")
            else:
                result = calculate_power(a, b)
                print(f"Результат: {a}^{b} = {result}")
        except ValueError:
            print("Помилка: Введені значення повинні бути числами (a - дійсне, b - ціле).")
        
        repeat = input("Бажаєте обчислити іншу степінь? (т/н): ").lower()
        if repeat != 'т':
            break

# Головне меню
def main():
    while True:
        clear_screen()
        print("======================================")
        print("Калькулятор факторіалу та степеня числа")
        print("======================================")
        print("1. Обчислити факторіал")
        print("2. Обчислити степінь")
        print("3. Теоретичний матеріал")
        print("4. Інформація про автора")
        print("5. Вихід")
        try:
            choice = int(input("Введіть номер (1-5): "))
            if choice == 1:
                factorial_menu()
            elif choice == 2:
                power_menu()
            elif choice == 3:
                theoretical_menu()
            elif choice == 4:
                show_author_info()
            elif choice == 5:
                print("Дякуємо за використання програми!")
                break
            else:
                print("Невірний вибір. Спробуйте ще раз.")
        except ValueError:
            print("Невірний вибір. Спробуйте ще раз.")

if __name__ == "__main__":
    main()