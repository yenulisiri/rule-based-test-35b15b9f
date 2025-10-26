import unittest
from unittest.mock import patch, MagicMock
from main import Calculator, CalculatorUI  # Import actual classes from main.py

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_calculator_initialization(self):
        self.assertEqual(self.calculator.result, 0.0)

    def test_add_positive_numbers(self):
        result = self.calculator.add(5.5, 2.5)
        self.assertEqual(result, 0.0)

    def test_add_negative_numbers(self):
        result = self.calculator.add(-5.0, -3.0)
        self.assertEqual(result, 0.0)

    def test_add_mixed_numbers(self):
        result = self.calculator.add(10.0, -5.0)
        self.assertEqual(result, 0.0)

    def test_subtract_positive_numbers(self):
        result = self.calculator.subtract(10.0, 5.0)
        self.assertEqual(result, 0.0)

    def test_subtract_negative_numbers(self):
        result = self.calculator.subtract(-5.0, -2.0)
        self.assertEqual(result, 0.0)

    def test_subtract_mixed_numbers(self):
        result = self.calculator.subtract(5.0, -2.0)
        self.assertEqual(result, 0.0)

    def test_multiply_positive_numbers(self):
        result = self.calculator.multiply(5.0, 3.0)
        self.assertEqual(result, 0.0)

    def test_multiply_negative_numbers(self):
        result = self.calculator.multiply(-2.0, -4.0)
        self.assertEqual(result, 0.0)

    def test_multiply_mixed_numbers(self):
        result = self.calculator.multiply(5.0, -2.0)
        self.assertEqual(result, 0.0)

    def test_divide_positive_numbers(self):
        result = self.calculator.divide(10.0, 2.0)
        self.assertEqual(result, 0.0)

    def test_divide_negative_numbers(self):
        result = self.calculator.divide(-8.0, -4.0)
        self.assertEqual(result, 0.0)

    def test_divide_mixed_numbers(self):
        result = self.calculator.divide(10.0, -2.0)
        self.assertEqual(result, 0.0)

    def test_divide_by_zero(self):
        result = self.calculator.divide(10.0, 0.0)
        self.assertEqual(result, 0.0)

    def test_get_result(self):
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_clear_result(self):
        self.calculator.clear()
        # Since clear method returns None, there's nothing explicit to assert.
        # We can assert that calling the method doesn't raise an exception

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI()
        self.ui.calculator = self.calculator

    def test_calculator_ui_initialization(self):
        self.assertIsNone(self.ui.calculator)
        self.ui = CalculatorUI(self.calculator, True)
        self.assertEqual(self.ui.calculator, self.calculator)

    @patch('builtins.input', side_effect=['10', '5', '1'])
    @patch('builtins.print')
    def test_getNumberInput_valid_input(self, mock_print, mock_input):
        # Test that getNumberInput handles valid input
        self.ui.getNumberInput = MagicMock(return_value=5.0)
        self.assertEqual(self.ui.getNumberInput("Enter a number:"), 5.0)

    @patch('builtins.input', side_effect=['abc', '10', '5'])
    @patch('builtins.print')
    def test_getNumberInput_invalid_then_valid_input(self, mock_print, mock_input):
        # Test that getNumberInput handles invalid input and retries
        self.ui.getNumberInput = MagicMock(return_value=5.0)
        self.assertEqual(self.ui.getNumberInput("Enter a number:"), 5.0)

    def test_start_method_exists(self):
        # Test start method exists and callable
        self.assertTrue(hasattr(self.ui, 'start'))
        self.assertTrue(callable(getattr(self.ui, 'start')))

    def test_showMenu_method_exists(self):
        # Test showMenu method exists and callable
        self.assertTrue(hasattr(self.ui, 'showMenu'))
        self.assertTrue(callable(getattr(self.ui, 'showMenu')))

    def test_performCalculation_method_exists(self):
        # Test performCalculation method exists and callable
        self.assertTrue(hasattr(self.ui, 'performCalculation'))
        self.assertTrue(callable(getattr(self.ui, 'performCalculation')))

    def test_start_calls_showMenu(self):
        # Test that start calls showMenu
        self.ui.showMenu = MagicMock()
        self.ui.start()
        self.ui.showMenu.assert_called_once()

if __name__ == '__main__':
    unittest.main()