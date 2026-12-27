from dataformula.evaluator import evaluate_equation

def load_file(filepath, dataframes):

    with open(filepath, "r") as file:

        for line_number, line in enumerate(file, start=1):

            # Ignore blank lines
            line = line.strip()

            if not line:
                continue

            try:
                evaluate_equation(line, dataframes)

            except Exception as e:
                raise ValueError(
                    f"Error on line {line_number}: {e}"
                ) from e