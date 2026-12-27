"""Операции варианта 19. Индексы начинаются с нуля."""


def negative_indices(matrix):
    """№ 3. Координаты отрицательных элементов."""
    return [(i, j) for i, row in enumerate(matrix)
            for j, value in enumerate(row) if value < 0]
