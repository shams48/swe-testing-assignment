# Quick-Calc

Quick-Calc is a lightweight command-line calculator written in Python. It supports the four fundamental arithmetic operations — addition, subtraction, multiplication, and division — with graceful handling of edge cases such as division by zero. The project is intentionally simple so that the focus can remain on code quality, testability, and a well-structured testing strategy.

---

## Setup

**Requirements:** Python 3.10 or later. No third-party runtime dependencies.

```bash
# Clone the repository
git clone https://github.com/<your-username>/swe-testing-assignment.git
cd swe-testing-assignment

# (Optional) create a virtual environment
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# Run the application
python main.py
```

---

## How to Run Tests

Install the test dependency, then run the full suite:

```bash
pip install pytest
pytest tests/test_calculator.py -v
```

All 22 tests should pass. A coverage report can be generated with:

```bash
pip install pytest-cov
pytest tests/test_calculator.py --cov=calculator --cov-report=term-missing
```

---

## Testing Framework Research

### Pytest vs Unittest

Python ships with `unittest` in its standard library, making it immediately available without any installation. It follows the classic xUnit pattern — test cases are classes that inherit from `unittest.TestCase`, and assertions are made through methods like `assertEqual` and `assertRaises`. This explicitness can be helpful in large teams where consistency matters, but it introduces significant boilerplate: every file must import the module, every class must subclass `TestCase`, and every method must begin with `test_`. For a project of any size, this ceremony adds up quickly.

`pytest` takes a fundamentally different approach. Tests are plain functions or classes — no inheritance required — and assertions use Python's built-in `assert` keyword with rich, human-readable failure messages generated automatically. It supports fixtures (reusable setup/teardown logic shared across tests), parametrise decorators for data-driven tests, and a plugin ecosystem covering coverage, HTML reports, mocking, and more. The developer experience is noticeably smoother: running `pytest` discovers and executes tests with a single command, and failures are formatted clearly with diffs showing exactly what went wrong.

For Quick-Calc, `pytest` was the obvious choice. The project has no pre-existing dependency on the standard library's `unittest`, the test suite benefits from `pytest.approx` for floating-point comparisons, and the fixture system will be valuable if the project grows. The brevity of `pytest`-style tests also makes them easier to read during code review, which aligns with the assignment's emphasis on code quality.

---

## Project Structure

```
swe-testing-assignment/
├── calculator.py       # Core logic — pure functions and Calculator class
├── main.py             # Command-line interface
├── tests/
│   └── test_calculator.py   # Full test suite (unit + integration)
├── README.md
├── TESTING.md
└── .gitignore
```

---

## Usage Example

```
> 5
Display: 5
> +
Operation '+' set. Enter the second number.
> 3
Display: 3
> =
Display: 8
> c
Display: 0
```
