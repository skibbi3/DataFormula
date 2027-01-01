import re

from dataformula.operators import (
    UNARY_OPERATORS,
    BINARY_OPERATORS,
)
from dataformula.functions import FUNCTIONS

# Operator precedence
PRECEDENCE = {
    "+": 1,
    "-": 1,
    "*": 2,
    "/": 2,
    "^": 4,
    "NEG": 3,
}

# Associativity
RIGHT_ASSOCIATIVE = {"^", "NEG"}

def infixconverter(expressions):

    converted = []

    for line in expressions:

        # Separate assignment from expression
        dataframe_name, equation = line.split(":", 1)
        target, expression = equation.split("=", 1)

        dataframe_name = dataframe_name.strip()
        target = target.strip()

        # Tokenise infix expression
        tokens = re.findall(
            r'\d+(?:\.\d*)?(?:[eE][+-]?\d+)?'
            r'|[A-Za-z_][A-Za-z0-9_]*'
            r'|[()+\-*/^,]',
            expression
        )

        output = []
        operators = []

        # Track whether an operand is expected
        expecting_operand = True

        for i, token in enumerate(tokens):

            # Numeric literals and column names
            if re.fullmatch(
                r'\d+(?:\.\d*)?(?:[eE][+-]?\d+)?'
                r'|[A-Za-z_][A-Za-z0-9_]*',
                token
            ):

                # Function names are followed by parentheses
                is_function = (
                    i + 1 < len(tokens)
                    and tokens[i + 1] == "("
                    and (token in FUNCTIONS or token in UNARY_OPERATORS)
                )

                if is_function:
                    operators.append(token)

                else:
                    if not expecting_operand:
                        raise ValueError(
                            f"Unexpected operand: {token}"
                        )

                    output.append(token)
                    expecting_operand = False

            # Parentheses
            elif token == "(":

                operators.append({
                    "type": "LPAREN",
                    "commas": 0,
                    "function": (
                        operators[-1]
                        if operators and isinstance(operators[-1], str)
                        and (
                            operators[-1] in FUNCTIONS
                            or operators[-1] in UNARY_OPERATORS
                        )
                        else None
                    )
                })

                expecting_operand = True

            elif token == ")":

                while operators and not isinstance(operators[-1], dict):
                    output.append(operators.pop())

                if not operators:
                    raise ValueError("Mismatched parentheses")

                frame = operators.pop()

                if frame["function"] is not None:

                    function_name = frame["function"]

                    arity = (
                        FUNCTIONS[function_name]["arity"]
                        if function_name in FUNCTIONS
                        else 1
                    )

                    argument_count = frame["commas"] + 1

                    if arity is not None and argument_count != arity:
                        raise ValueError(
                            f"{function_name} expects {arity} arguments, "
                            f"got {argument_count}"
                        )

                    operators.pop()
                    output.append(function_name)

                expecting_operand = False

            # Function argument separator
            elif token == ",":

                while operators and not isinstance(operators[-1], dict):
                    output.append(operators.pop())

                if not operators:
                    raise ValueError("Unexpected comma")

                operators[-1]["commas"] += 1
                expecting_operand = True

            # Operators
            elif token in BINARY_OPERATORS:

                # Unary minus
                if expecting_operand and token == "-":

                    if "NEG" not in UNARY_OPERATORS:
                        raise ValueError("Unary negation is not supported")

                    token = "NEG"

                elif expecting_operand:
                    raise ValueError(
                        f"Unexpected operator: {token}"
                    )

                while operators and not isinstance(operators[-1], dict):

                    top = operators[-1]

                    if top in FUNCTIONS or top in UNARY_OPERATORS:
                        break

                    higher_precedence = (
                        PRECEDENCE[top] > PRECEDENCE[token]
                    )

                    equal_left_associative = (
                        PRECEDENCE[top] == PRECEDENCE[token]
                        and token not in RIGHT_ASSOCIATIVE
                    )

                    if higher_precedence or equal_left_associative:
                        output.append(operators.pop())

                    else:
                        break

                operators.append(token)
                expecting_operand = True

        # Drain remaining operators
        while operators:

            top = operators.pop()

            if isinstance(top, dict):
                raise ValueError("Mismatched parentheses")

            output.append(top)

        # Reconstruct assignment in RPN
        converted.append(
            f"{dataframe_name}: {target} = {' '.join(output)}"
        )

    return converted
