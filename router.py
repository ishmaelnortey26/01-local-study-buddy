import re
from tools import calculator
import ast



def extract_expression(question):
    question = question.strip()

    if question.lower().startswith("what is "):
        expression = question[8:]
        return expression.rstrip("?").strip()

    return question.rstrip("?").strip()


def evaluate_node(node):
    if isinstance(node, ast.Constant):
        if type(node.value) in (int, float):
            return node.value
        raise ValueError("Only numbers are supported")


    
    if isinstance(node, ast.UnaryOp):
        if isinstance(node.op, ast.USub):
            value = evaluate_node(node.operand)
            return -value


    
    if isinstance(node, ast.BinOp):
        left = evaluate_node(node.left)

        if isinstance(left, str):
            return left

        right = evaluate_node(node.right)

        if isinstance(right, str):
            return right

        if isinstance(node.op, ast.Add):
            return calculator(left, right, "add")

        elif isinstance(node.op, ast.Sub):
            return calculator(left, right, "subtract")

        elif isinstance(node.op, ast.Mult):
            return calculator(left, right, "multiply")

        elif isinstance(node.op, ast.Div):
            return calculator(left, right, "divide")

    raise ValueError("Unsupported expression")


def evaluate_expression(expression):
    tree = ast.parse(expression, mode="eval")
    return evaluate_node(tree.body)

def needs_calculator(question):
    question = question.lower()

    keywords = ["multiply", "multiplied", "times", "×"]

    for keyword in keywords:
        if keyword in question:
            return True

    return False



def extract_numbers(question):
    numbers = re.findall(r"-?\d+(?:\.\d+)?", question)

    if len(numbers) < 2:
        return None

    return [float(number) for number in numbers]


def detect_operation(question):
    question = question.lower()

    if any(word in question for word in ["multiply", "multiplied", "times", "×"]):
        return "multiply"

    if any(word in question for word in ["plus", "add"]):
        return "add"

    if any(word in question for word in ["minus", "subtract"]):
        return "subtract"

    if any(word in question for word in ["divide", "divided"]):
        return "divide"

    return None





def route_word_question(question):

    operation = detect_operation(question)

    if operation is None:
        return None

    numbers = extract_numbers(question)

    if numbers is None:
        return None

    result = numbers[0]

    for number in numbers[1:]:
        result = calculator(result, number, operation)

        if isinstance(result, str):
          return result

    return result


def route_question(question):
    expression = extract_expression(question)

    try:
        result = evaluate_expression(expression)
        return result

    except (SyntaxError, ValueError, TypeError):
        return route_word_question(question)






if __name__ == "__main__":

    print(route_question("What is 20 * (10 / 0)?"))

    # print(route_question("What is 2 - 8?"))
    # print(route_question("What is 10 + 20 * 3?"))
    # print(route_question("What is 10 plus 20?"))
    # print(route_question("Explain Python classes"))

    # print(extract_expression("What is 2 - 8?"))
    # print(extract_expression("What is 10 + 20 * 3?"))
    # print(extract_expression("(10 + 20) * 3"))

    # print(evaluate_expression("2 - 8"))
    # print(evaluate_expression("(10 + 20) * 3"))



    # print(route_question("What is -10 plus 2.5?"))
    # print(route_question("What is 3.5 multiplied by 2?"))
    # print(route_question("What is -20 divided by -4?"))
    # print(route_question("What is 10.5 plus 20.5 plus 30?"))

# 



    # print(extract_numbers("What is -10 plus 2.5?"))
    # print(extract_numbers("What is 3.5 multiplied by 2?"))
    # print(extract_numbers("What is -20 divided by -4?"))
    # print(extract_numbers("What is 10 plus 20 plus 30?"))



    # print(route_question("What is 10 plus 20 plus 30?"))
    # print(route_question("What is 2 multiplied by 3 multiplied by 4?"))
    # print(route_question("What is 100 minus 20 minus 10?"))
    # print(route_question("What is 100 divided by 2 divided by 5?"))





    # print(extract_numbers("What is 10 plus 20 plus 30?"))
    # print(extract_numbers("What is 5 plus 10 plus 15 plus 20?"))
    # print(extract_numbers("What is 25 plus 48?"))





    # print(route_question("What is 25 plus 48?"))
    # print(route_question("What is 25 minus 10?"))
    # print(route_question("What is 12 multiplied by 8?"))
    # print(route_question("What is 48 divided by 6?"))
    # print(route_question("Explain Python classes"))






    # print(route_question("What is 25 multiplied by 48?"))
    # print(route_question("What is 347 times 829?"))
    # print(route_question("Explain Python classes"))


    # print(needs_calculator("What is 25 multiplied by 48?"))
    # print(needs_calculator("Explain Python classes"))
    # print(needs_calculator("What is 12 times 8?"))

    # print(extract_numbers("What is 25 multiplied by 48?"))

    # print(extract_numbers("What is 347 times 829?"))

    # print(extract_numbers("Explain Python classes"))