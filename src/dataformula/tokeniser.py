def tokenise(line):

    dataframe_name, equation = line.split(":", 1)
    target, expression = equation.split("=", 1)

    dataframe_name = dataframe_name.strip()
    target = target.strip()

    tokens = expression.split()

    return dataframe_name, target, tokens