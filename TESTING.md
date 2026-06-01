# Testing Strategy — Quick-Calc

This document describes the testing approach taken for Quick-Calc, explains design decisions, and maps the strategy explicitly to the concepts covered in Lecture 3.

---

## 1. Testing Strategy

### What was tested

The test suite covers every public function in `calculator.py`:

- All four arithmetic operations (`add`, `subtract`, `multiply`, `divide`) via pure-function unit tests.
- Edge cases: division by zero, negative operands, floating-point inputs, very large numbers, and a zero dividend.
- The `Calculator` state machine through integration tests that exercise the full input → operation → result → clear cycle.

### What was not tested

- **The CLI (`main.py`)**: The command-line interface was deliberately excluded from automated tests. Testing it would require capturing stdin/stdout, which adds complexity without meaningfully increasing confidence in the calculation logic. The interface is a thin wrapper; correctness lives in `calculator.py`.
- **Performance / non-functional behaviour**: Response times and memory usage were not measured. For a calculator operating on primitive floats, these concerns are irrelevant at this scale.
- **UI rendering**: There is no graphical interface, so layout and display testing does not apply.

### Overall approach

The core design decision was to separate *pure logic* (the four functions in `calculator.py`) from *stateful behaviour* (the `Calculator` class) and from the *interface* (`main.py`). This separation makes each layer independently testable and keeps the unit tests fast and deterministic.

---

## 2. Lecture Concepts

### The Testing Pyramid

The testing pyramid recommends a large base of fast unit tests, a smaller middle layer of integration tests, and a minimal top layer of slow end-to-end tests. This project reflects those proportions:

| Layer | Count | Proportion |
|---|---|---|
| Unit tests | 18 | 82 % |
| Integration tests | 4 | 18 % |
| End-to-end (UI) | 0 | 0 % |

The pyramid shape is intentional. Unit tests are cheap to write, run in milliseconds, and pinpoint failures precisely. Integration tests verify that the layers cooperate but are fewer because they are inherently slower and harder to maintain. No end-to-end tests exist because the CLI interface is minimal and the cost of automating it exceeds the benefit at this project's scale.

### Black-box vs White-box Testing

**Unit tests use white-box testing.** Because the implementation of each function is visible and simple, tests were written to exercise specific internal paths — for example, the `b == 0` branch in `divide` is targeted by `test_divide_by_zero_raises`. Knowing the implementation allows for deliberate branch coverage.

**Integration tests use black-box testing.** The `TestCalculatorIntegration` tests treat `Calculator` as an opaque object. They interact only through the public methods (`input_number`, `set_operation`, `calculate`, `clear`) and assert on observable outputs (`display`). Internal state (`_pending`, `_op`) is never inspected directly. This mirrors how a real user — or a future UI layer — would interact with the class.

### Functional vs Non-Functional Testing

All tests in this suite are **functional tests**: they verify that the software does what it is specified to do. The specification (Section 2 of the assignment) defines correct outputs for each operation and requires graceful division-by-zero handling; the tests validate exactly those properties.

**Non-functional aspects — performance, security, usability — were intentionally not tested.** For a stateless calculator running on a single machine with no network access, performance and security are not meaningful concerns. Usability is a human-judgement concern better addressed through peer review than automation.

### Regression Testing

The test suite serves directly as a regression guard. Any future change to `calculator.py` — a refactor, a new operation, a bug fix — can be validated instantly with `pytest tests/test_calculator.py`. If a commit inadvertently breaks existing behaviour (e.g. alters how `multiply` handles negative numbers), the corresponding unit test will fail before the code is merged. This is the core value of a written test suite: it encodes the expected behaviour of the system at a point in time and automatically enforces it in every subsequent run.

To strengthen regression coverage in future versions, the suite could be extended with:
- Parametrised tests using `@pytest.mark.parametrize` to cover a wider range of inputs without duplicating test code.
- Property-based tests (via the `hypothesis` library) to generate random inputs automatically and discover unexpected edge cases.

---

## 3. Test Results Summary

All tests were executed with `pytest tests/test_calculator.py -v` on Python 3.12.

| Test name | Type | Status |
|---|---|---|
| `TestAddition::test_add_positive_numbers` | Unit | ✅ Pass |
| `TestAddition::test_add_negative_numbers` | Unit | ✅ Pass |
| `TestAddition::test_add_mixed_sign` | Unit | ✅ Pass |
| `TestAddition::test_add_floats` | Unit | ✅ Pass |
| `TestSubtraction::test_subtract_positive_numbers` | Unit | ✅ Pass |
| `TestSubtraction::test_subtract_resulting_in_negative` | Unit | ✅ Pass |
| `TestMultiplication::test_multiply_positive_numbers` | Unit | ✅ Pass |
| `TestMultiplication::test_multiply_by_zero` | Unit | ✅ Pass |
| `TestMultiplication::test_multiply_negative_numbers` | Unit | ✅ Pass |
| `TestMultiplication::test_multiply_large_numbers` | Unit | ✅ Pass |
| `TestDivision::test_divide_positive_numbers` | Unit | ✅ Pass |
| `TestDivision::test_divide_resulting_in_float` | Unit | ✅ Pass |
| `TestDivision::test_divide_by_zero_raises` | Unit | ✅ Pass |
| `TestDivision::test_divide_negative_dividend` | Unit | ✅ Pass |
| `TestEdgeCases::test_add_very_large_numbers` | Unit | ✅ Pass |
| `TestEdgeCases::test_subtract_decimal_numbers` | Unit | ✅ Pass |
| `TestEdgeCases::test_multiply_decimal_numbers` | Unit | ✅ Pass |
| `TestEdgeCases::test_divide_zero_dividend` | Unit | ✅ Pass |
| `TestCalculatorIntegration::test_full_addition_flow` | Integration | ✅ Pass |
| `TestCalculatorIntegration::test_clear_resets_display_to_zero` | Integration | ✅ Pass |
| `TestCalculatorIntegration::test_division_by_zero_in_flow` | Integration | ✅ Pass |
| `TestCalculatorIntegration::test_sequential_operations` | Integration | ✅ Pass |

**Total: 22 passed, 0 failed.**
