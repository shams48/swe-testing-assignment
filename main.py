"""
Quick-Calc — command-line interface.
Run with:  python main.py
"""

from calculator import Calculator, DivisionByZeroError


BANNER = """
╔══════════════════════════════╗
║         Quick-Calc           ║
║  Type 'help' for commands.   ║
╚══════════════════════════════╝
"""

HELP = """
Commands:
  <number>          Enter a number (e.g. 42, -3.14)
  + - * /           Set the operation after entering the first number
  =                 Calculate the result
  c                 Clear (reset to 0)
  q                 Quit
"""


def run():
    calc = Calculator()
    print(BANNER)
    print(f"Display: {calc.display}")

    while True:
        raw = input("\n> ").strip().lower()

        if raw in ("q", "quit", "exit"):
            print("Goodbye.")
            break

        elif raw in ("h", "help"):
            print(HELP)

        elif raw in ("c", "clear"):
            calc.clear()
            print(f"Display: {calc.display}")

        elif raw in ("+", "-", "*", "/"):
            try:
                calc.set_operation(raw)
                print(f"Operation '{raw}' set. Enter the second number.")
            except ValueError as e:
                print(f"Error: {e}")

        elif raw in ("=", "enter"):
            try:
                result = calc.calculate()
                print(f"Display: {calc.display}")
            except RuntimeError as e:
                print(f"Error: {e}")
            except DivisionByZeroError:
                print("Error: Cannot divide by zero.")
                calc.clear()

        else:
            try:
                calc.input_number(float(raw))
                print(f"Display: {calc.display}")
            except ValueError:
                print(f"Unknown command: '{raw}'. Type 'help' for usage.")


if __name__ == "__main__":
    run()
