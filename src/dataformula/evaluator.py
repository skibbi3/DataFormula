import pandas as pd

from dataformula.tokeniser import tokenise
from dataformula.operators import (
    UNARY_OPERATORS,
    BINARY_OPERATORS,
)
from dataformula.functions import FUNCTIONS

def evaluate_equation(line, dataframes):

    stack = []

    # Tokenise expression
    dataframe_name, target, tokens = tokenise(line)

    # Initialise dataframe if it doesn't exist
    if dataframe_name not in dataframes:
        dataframes[dataframe_name] = pd.DataFrame()

    dataframe = dataframes[dataframe_name]

    for token in tokens:

        # Unary operators
        if token in UNARY_OPERATORS:

            if len(stack) < 1:
                raise ValueError(f"Insufficient operands for {token}")

            a = stack.pop()
            result = UNARY_OPERATORS[token](a)
            stack.append(result)

        # Binary operators
        elif token in BINARY_OPERATORS:

            if len(stack) < 2:
                raise ValueError(f"Insufficient operands for {token}")

            b = stack.pop()
            a = stack.pop()

            result = BINARY_OPERATORS[token](a, b)
            stack.append(result)

        # Functions
        elif token in FUNCTIONS:

            function = FUNCTIONS[token]["function"]
            arity = FUNCTIONS[token]["arity"]

            if arity is None:

                # Variable-arity functions consume the entire stack
                if not stack:
                    raise ValueError(f"Insufficient operands for {token}")

                args = stack.copy()
                stack.clear()

            else:

                if len(stack) < arity:
                    raise ValueError(f"Insufficient operands for {token}")

                args = [stack.pop() for _ in range(arity)]
                args.reverse()

            result = function(*args)
            stack.append(result)

        # Numeric literals
        else:

            try:
                value = float(token)
                stack.append(value)

            except ValueError:

                # Dataframe columns
                if token in dataframe.columns:
                    stack.append(dataframe[token])

                else:
                    raise ValueError(f"Unknown token: {token}")

    # Validate final stack
    if len(stack) != 1:
        raise ValueError("Invalid expression")

    # Validate assignment
    if target in dataframe.columns:
        raise ValueError(f"Column already exists: {target}")

    result = stack.pop()

    # Validate result length
    if isinstance(result, pd.Series):
        if not dataframe.empty and len(result) != len(dataframe):
            raise ValueError("Result length does not match dataframe length")

        dataframe[target] = result.values

    else:
        dataframe[target] = result