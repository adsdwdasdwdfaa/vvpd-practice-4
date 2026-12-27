"""Проверки варианта 19."""
import unittest
from io import StringIO
from unittest.mock import patch

import main
import operations as ops


class OperationsTests(unittest.TestCase):
    matrix = [[-1, 0, 7], [2, 3, 4], [1, -5, 6]]

    def test_negative(self):
        self.assertEqual(ops.negative_indices(self.matrix), [(0, 0), (2, 1)])
        self.assertEqual(ops.negative_indices([[0]]), [])

    def test_odd(self):
        self.assertEqual(ops.odd_sum([[0]*4, [1, 2, 3, 4], [0]*4, [5, 6, 7, 8]]), 20)
        self.assertEqual(ops.odd_sum([[5]]), 0)

    def test_row(self):
        self.assertEqual(ops.best_row(self.matrix), (1, 9))
        self.assertEqual(ops.best_row([[-5], [-2], [-2]]), (1, -2))

    def test_column(self):
        self.assertEqual(ops.best_column(self.matrix), (2, 17))
        self.assertEqual(ops.best_column([[-2, -2, -3]]), (0, -2))

    def test_positive(self):
        self.assertEqual(ops.positive_row_sum(self.matrix), 9)
        self.assertEqual(ops.positive_row_sum([[0, 8], [-1, 9]]), 0)
        self.assertEqual(ops.positive_row_sum([[1], [2]]), 3)


class MenuTests(unittest.TestCase):
    @patch("builtins.input", side_effect=["2"])
    def test_auto(self, _):
        matrix = main.create_matrix(2, 3)
        self.assertEqual([len(row) for row in matrix], [3, 3])
        self.assertTrue(all(0 <= x <= 100 for row in matrix for x in row))

    def run_menu(self, commands):
        with patch("builtins.input", side_effect=commands.split()), patch(
                "sys.stdout", new_callable=StringIO) as output:
            main.main()
        return output.getvalue()

    def test_back(self):
        output = self.run_menu("1 1 1 2 1 -42 2 3 3 5")
        self.assertIn("-42", output)

    def test_validation(self):
        output = self.run_menu("2 3 1 x 0 1 1 2 1 8 1 2 2 4 5")
        self.assertIn("Сначала задайте", output)
        self.assertIn("Введите целое", output)
        self.assertIn("положительным", output)
        self.assertEqual(output.count("Сначала создайте"), 2)
