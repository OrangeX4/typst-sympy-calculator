import unittest

import sympy

from DefaultTypstCalculator import get_default_calculator
from TypstConverter import TypstMathPrinter


class RegressionTests(unittest.TestCase):
    def test_dot(self):
        calculator = get_default_calculator()
        self.assertEqual(calculator.simplify('5 dot 5'), 25)
        self.assertEqual(calculator.simplify('5 times 5'), 25)

    def test_exp(self):
        calculator = get_default_calculator()
        self.assertEqual(calculator.simplify('exp(x)'), sympy.exp(sympy.Symbol('x')))

    def test_piecewise_output(self):
        x = sympy.Symbol('x')
        result = sympy.Piecewise((x, x > 0), (-x, True))
        self.assertEqual(
            TypstMathPrinter().doprint(result),
            'cases(x & "if" x > 0, -x & "otherwise")',
        )

    def test_piecewise_integration(self):
        calculator = get_default_calculator()
        result = calculator.simplify('1 / pi integral_(-pi)^pi x^2 cos n x dif x')
        self.assertIsInstance(result, sympy.Piecewise)
        self.assertTrue(TypstMathPrinter().doprint(result).startswith('cases('))

    def test_custom_function_isolation(self):
        first = get_default_calculator()
        second = get_default_calculator()
        first.define_function('custom')
        self.assertIn('custom', first.converter.id2type)
        self.assertNotIn('custom', second.converter.id2type)
        self.assertIsNot(first.converter.id2func, second.converter.id2func)


if __name__ == '__main__':
    unittest.main()
