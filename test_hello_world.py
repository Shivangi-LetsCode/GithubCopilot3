import pytest
from hello_world import calculator

@pytest.mark.parametrize(
    "a, b, operator, expected",
    [
        (10, 5, '+', 15),
        (10, 5, '-', 5),
        (10, 5, '*', 50),
        (10, 5, '/', 2),
        (5, 2, '+', 7),
        (5, 2, '-', 3),
        (5, 2, '*', 10),
        (5, 2, '/', 2.5),
        (3.5, 2.5, '+', 6.0),
        (3.5, 2.5, '-', 1.0),
        (3.5, 2.5, '*', 8.75),
        (3.5, 2.5, '/', 1.4),
    ]
)
def test_calculator_basic_operations(a, b, operator, expected):
    assert calculator(a, b, operator) == expected

def test_calculator_invalid_operator():
    assert calculator(1, 2, '%') == "Invalid operator"
    assert calculator(1, 2, '^') == "Invalid operator"
    assert calculator(1, 2, '') == "Invalid operator"

def test_calculator_division_by_zero():
    assert calculator(10, 0, '/') == "Error: Division by zero"

def test_calculator_type_error():
    # Passing a string as an operand should return an error message
    result = calculator("a", 2, '+')
    assert isinstance(result, str) and result.startswith("Error:")

    result = calculator(2, "b", '*')
    assert isinstance(result, str) and result.startswith("Error:")

def test_calculator_zero_operations():
    assert calculator(0, 0, '+') == 0
    assert calculator(0, 0, '-') == 0
    assert calculator(0, 0, '*') == 0
    # Division by zero already tested above