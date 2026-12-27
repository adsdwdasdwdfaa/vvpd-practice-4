"""Практическая работа № 4. Вариант 19."""
from random import randint


def choice(title, options):
    """Показывает меню и принимает только перечисленные команды."""
    while True:
        print("\n" + title)
        for key, label in options.items():
            print(f"{key}. {label}")
        key = input("Выбор: ").strip().lower()
        if key in options:
            return key
        print("Выберите пункт из списка.")


MENU = {"1": "Ввод размера массива", "2": "Создание массива",
        "3": "Просмотр массива", "4": "Выполнение функций", "5": "Выход"}


def integer(prompt, positive=False):
    """Повторяет ввод при ошибке."""
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Введите целое число.")
            continue
        if not positive or value > 0:
            return value
        print("Размер должен быть положительным.")


def read_size():
    width = integer("Ширина (столбцы): ", True)
    height = integer("Высота (строки): ", True)
    return height, width


def create_matrix(height, width):
    mode = choice("Создание", {"1": "Вручную", "2": "Автоматически", "3": "Назад"})
    if mode == "3":
        return None
    if mode == "2":
        return [[randint(0, 100) for _ in range(width)] for _ in range(height)]
    return [[integer(f"Элемент [{i}][{j}]: ") for j in range(width)]
            for i in range(height)]


def show_matrix(matrix):
    width = max(len(str(x)) for row in matrix for x in row)
    for row in matrix:
        print(" ".join(str(x).rjust(width) for x in row))
