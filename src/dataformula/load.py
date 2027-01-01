
from dataformula.evaluator import evaluate_equation
from dataformula.infixconverter import infixconverter


def load_file(filepath, dataframes, notation="RPN"):

    with open(filepath, "r") as file:

        lines = list(enumerate(file, start=1))

    first_line = True

    for line_number, line in lines:

        line = line.strip()

        # Ignore blank lines
        if not line:
            continue

        # Check for notation declaration on first non-blank line
        if first_line:

            first_line = False

            declaration = line.upper()

            if declaration == "NOTATION INFIX":
                notation = "INFIX"
                continue

            elif declaration == "NOTATION RPN":
                notation = "RPN"
                continue

        try:

            # Convert infix expressions to RPN
            if notation == "INFIX":
                line = infixconverter([line])[0]

            evaluate_equation(line, dataframes)

        except Exception as e:
            raise ValueError(
                f"Error on line {line_number}: {e}"
            ) from e

    return notation