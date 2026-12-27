"""Операции варианта 19. Индексы начинаются с нуля."""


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
