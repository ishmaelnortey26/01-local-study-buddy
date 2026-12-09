
from router import route_question
import pytest

def test_addition():
    result = route_question("What is 10 plus 20?")
    assert result == 30.0


def test_multiplication():
    result = route_question("What is 3 multiplied by 4?")
    assert result == 12.0


def test_negative_numbers():
    result = route_question("What is -10 plus 2.5?")
    assert result == -7.5


def test_division_by_zero():
    result = route_question("What is 100 divided by 0?")
    assert result == "Error: Cannot divide by zero"



@pytest.mark.parametrize(
    "question, expected",
    [
        ("What is 10 plus 20?", 30.0),
        ("What is 5 multiplied by 6?", 30.0),
        ("What is 100 minus 25?", 75.0),
        ("What is 20 divided by 4?", 5.0),
        ("What is -10 plus 2.5?", -7.5),
    ]
)
def test_calculations(question, expected):
    result = route_question(question)
    assert result == expected

def test_symbolic_subtraction():
    result = route_question("What is 2 - 8?")
    assert result == -6


def test_operator_precedence():
    result = route_question("What is 10 + 20 * 3?")
    assert result == 70

def test_nested_division_by_zero():
    result = route_question("What is 20 * (10 / 0)?")

    assert result == "Error: Cannot divide by zero"

def test_left_side_division_by_zero():
    result = route_question("What is (10 / 0) * 20?")

    assert result == "Error: Cannot divide by zero"
