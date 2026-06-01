"""
Quick-Calc — core calculation logic.
All operations are pure functions so they can be tested in isolation.
"""


class DivisionByZeroError(ValueError):
    """Raised when division by zero is attempted."""
    pass


def add(a: float, b: float) -> float:
    """Return the sum of a and b."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return a minus b."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of a and b."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return a divided by b. Raises DivisionByZeroError if b is zero."""
    if b == 0:
        raise DivisionByZeroError("Cannot divide by zero.")
    return a / b


class Calculator:
    """
    Stateful calculator that mirrors a physical calculator's behaviour.

    Attributes:
        current  -- the value currently shown on the display
        _pending -- the left-hand operand waiting for the next operation
        _op      -- the pending operator ('+', '-', '*', '/')
    """

    OPERATIONS = {
        '+': add,
        '-': subtract,
        '*': multiply,
        '/': divide,
    }

    def __init__(self):
        self.current: float = 0.0
        self._pending: float | None = None
        self._op: str | None = None

    # ------------------------------------------------------------------
    # Public interface
    # ------------------------------------------------------------------

    def input_number(self, value: float) -> None:
        """Set the current display value."""
        self.current = value

    def set_operation(self, op: str) -> None:
        """
        Store the current value as the left-hand operand and record the
        operator.  Raises ValueError for unsupported operators.
        """
        if op not in self.OPERATIONS:
            raise ValueError(f"Unsupported operation: '{op}'")
        self._pending = self.current
        self._op = op

    def calculate(self) -> float:
        """
        Apply the pending operation using the stored left-hand operand and
        the current display value.  Returns (and updates) the result.

        Raises RuntimeError  if no operation has been set.
        Raises DivisionByZeroError  if dividing by zero.
        """
        if self._op is None or self._pending is None:
            raise RuntimeError("No operation pending.")
        fn = self.OPERATIONS[self._op]
        self.current = fn(self._pending, self.current)
        self._pending = None
        self._op = None
        return self.current

    def clear(self) -> None:
        """Reset the calculator to its initial state."""
        self.current = 0.0
        self._pending = None
        self._op = None

    @property
    def display(self) -> str:
        """Return the display value as a clean string (no trailing .0)."""
        if self.current == int(self.current):
            return str(int(self.current))
        return str(self.current)
