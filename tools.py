
# tools.py

def calculator(a, b, operation):

    """
    Perform arithmetic on two numbers.

    operation must be one of:
    add, subtract, multiply, divide.
    """

    if operation == "add":
        return a + b

    elif operation == "subtract":
        return a - b

    elif operation == "multiply":
        return a * b

    elif operation == "divide":
        if b == 0:
            return "Error: Cannot divide by zero"

        return a / b

    else:
        return "Error: Unknown operation"
