"""
Quick-Calc test suite
=====================
Run all tests with:  pytest tests/test_calculator.py -v

Unit tests  — test individual pure functions in isolation.
Integration tests — test the full Calculator state machine end-to-end.
"""

import pytest
from calculator import Calculator, DivisionByZeroError, add, subtract, multiply, divide


# ======================================================================
# Unit tests — pure functions
# ======================================================================

class TestAddition:
    def test_add_positive_numbers(self):
        assert add(5, 3) == 8

    def test_add_negative_numbers(self):
        assert add(-4, -6) == -10

    def test_add_mixed_sign(self):
        assert add(-3, 7) == 4

    def test_add_floats(self):
        assert add(0.1, 0.2) == pytest.approx(0.3)


class TestSubtraction:
    def test_subtract_positive_numbers(self):
        assert subtract(10, 4) == 6

    def test_subtract_resulting_in_negative(self):
        assert subtract(3, 10) == -7


class TestMultiplication:
    def test_multiply_positive_numbers(self):
        assert multiply(6, 7) == 42

    def test_multiply_by_zero(self):
        assert multiply(99, 0) == 0

    def test_multiply_negative_numbers(self):
        assert multiply(-3, -4) == 12

    def test_multiply_large_numbers(self):
        assert multiply(1_000_000, 1_000_000) == 1_000_000_000_000


class TestDivision:
    def test_divide_positive_numbers(self):
        assert divide(20, 4) == 5.0

    def test_divide_resulting_in_float(self):
        assert divide(1, 3) == pytest.approx(0.3333, rel=1e-3)

    def test_divide_by_zero_raises(self):
        with pytest.raises(DivisionByZeroError):
            divide(10, 0)

    def test_divide_negative_dividend(self):
        assert divide(-9, 3) == -3.0


# Edge cases
class TestEdgeCases:
    def test_add_very_large_numbers(self):
        assert add(10**15, 10**15) == 2 * 10**15

    def test_subtract_decimal_numbers(self):
        assert subtract(1.5, 0.5) == pytest.approx(1.0)

    def test_multiply_decimal_numbers(self):
        assert multiply(2.5, 4.0) == pytest.approx(10.0)

    def test_divide_zero_dividend(self):
        assert divide(0, 5) == 0.0


# ======================================================================
# Integration tests — Calculator state machine
# ======================================================================

class TestCalculatorIntegration:
    """
    Each test simulates a full user interaction through the Calculator
    class, verifying that the input layer and calculation logic cooperate
    correctly.
    """

    def test_full_addition_flow(self):
        """Simulate: 5 [+] 3 [=] → expect display '8'."""
        calc = Calculator()
        calc.input_number(5)
        calc.set_operation('+')
        calc.input_number(3)
        calc.calculate()
        assert calc.display == '8'

    def test_clear_resets_display_to_zero(self):
        """After a calculation, pressing Clear must reset the display to '0'."""
        calc = Calculator()
        calc.input_number(100)
        calc.set_operation('*')
        calc.input_number(5)
        calc.calculate()
        assert calc.display == '500'
        calc.clear()
        assert calc.display == '0'

    def test_division_by_zero_in_flow(self):
        """Dividing by zero through the state machine must raise DivisionByZeroError."""
        calc = Calculator()
        calc.input_number(7)
        calc.set_operation('/')
        calc.input_number(0)
        with pytest.raises(DivisionByZeroError):
            calc.calculate()

    def test_sequential_operations(self):
        """Chain: 10 [-] 3 [=] then [*] 2 [=] → expect 14."""
        calc = Calculator()
        calc.input_number(10)
        calc.set_operation('-')
        calc.input_number(3)
        calc.calculate()       # → 7
        calc.set_operation('*')
        calc.input_number(2)
        calc.calculate()       # → 14
        assert calc.display == '14'
