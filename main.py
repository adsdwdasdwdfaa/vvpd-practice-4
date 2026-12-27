"""Практическая работа № 4. Вариант 19."""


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
