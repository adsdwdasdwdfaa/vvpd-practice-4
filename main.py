"""Практическая работа № 4. Вариант 19."""
from random import randint



def negative_indices(matrix):
    """№ 3. Координаты отрицательных элементов."""
    return [(i, j) for i, row in enumerate(matrix)
            for j, value in enumerate(row) if value < 0]


def odd_sum(matrix):
    """№ 4. Сумма элементов с двумя нечётными индексами."""
    return sum(sum(row[1::2]) for row in matrix[1::2])


def best_row(matrix):
    """№ 20. Индекс первой строки с максимальной суммой и её сумма."""
    sums = [sum(row) for row in matrix]
    largest = max(sums)
    return sums.index(largest), largest


def best_column(matrix):
    """№ 21. Столбцы исходного массива становятся строками."""
    return best_row(zip(*matrix))


def positive_row_sum(matrix):
    """№ 31. Сумма строк, где каждый элемент строго положителен."""
    return sum(sum(row) for row in matrix if all(x > 0 for x in row))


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


def functions(matrix):
    options = {
        "а": "Индексы отрицательных элементов",
        "б": "Сумма элементов с двумя нечётными индексами",
        "в": "Строка с наибольшей суммой",
        "г": "Столбец с наибольшей суммой",
        "д": "Сумма элементов строго положительных строк",
        "е": "Назад",
    }
    while True:
        command = choice("Функции (индексы с нуля)", options)
        if command == "е":
            return
        if command == "а":
            print("Индексы:", negative_indices(matrix) or "нет отрицательных элементов")
        elif command == "б":
            print("Сумма:", odd_sum(matrix))
        elif command == "в":
            index, total = best_row(matrix)
            print(f"Строка [{index}]: {matrix[index]}, сумма: {total}")
        elif command == "г":
            index, total = best_column(matrix)
            column = [row[index] for row in matrix]
            print(f"Столбец [{index}]: {column}, сумма: {total}")
        else:
            print("Сумма:", positive_row_sum(matrix))
        input("Назад — нажмите Enter ")


def main():
    size = matrix = None
    while True:
        command = choice("Матрицы • Вариант 19", MENU)
        if command == "5":
            return
        if command == "1":
            new_size = read_size()
            if new_size != size:
                matrix = None
            size = new_size
        elif command == "2":
            if size is None:
                print("Сначала задайте размер массива.")
                continue
            result = create_matrix(*size)
            if result is not None:
                matrix = result
        elif matrix is None:
            print("Сначала создайте массив.")
        elif command == "3":
            show_matrix(matrix)
        else:
            functions(matrix)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nРабота завершена.")
