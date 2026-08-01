import unittest

from calculator import evaluate_expression


class CalculatorTests(unittest.TestCase):
    def test_basic_arithmetic(self):
        self.assertEqual(evaluate_expression("2 + 3 * 4"), 14)

    def test_parentheses(self):
        self.assertEqual(evaluate_expression("(10 + 5) * 2"), 30)

    def test_math_function(self):
        self.assertEqual(evaluate_expression("sqrt(16)"), 4)

    def test_constant(self):
        self.assertAlmostEqual(evaluate_expression("sin(pi/2)"), 1.0)


if __name__ == "__main__":
    unittest.main()
