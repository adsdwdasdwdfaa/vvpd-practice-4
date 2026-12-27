"""Операции варианта 19. Индексы начинаются с нуля."""


def negative_indices(matrix):
    """№ 3. Координаты отрицательных элементов."""
    return [(i, j) for i, row in enumerate(matrix)
            for j, value in enumerate(row) if value < 0]


def odd_sum(matrix):
    """№ 4. Сумма элементов с двумя нечётными индексами."""
    return sum(sum(row[1::2]) for row in matrix[1::2])
