import pandas as pd

from dataformula.evaluator import evaluate_equation
from dataformula.load import load_file
from dataformula.infixconverter import infixconverter

class DataFormula:

    def __init__(self):
        self.dataframes = {}
        self.notation = "RPN"

    def add_notation(self, notation):
        notation = notation.upper()

        if notation not in ("RPN", "INFIX"):
            raise ValueError(f"Unsupported notation: {notation}")

        self.notation = notation

    def add_dataframe(self, name: str, dataframe: pd.DataFrame):
        if name in self.dataframes:
            raise ValueError(f"Dataframe '{name}' already exists")

        self.dataframes[name] = dataframe.copy()

    def get_dataframe(self, name: str) -> pd.DataFrame:
        return self.dataframes[name]

    def remove_dataframe(self, name: str):
        del self.dataframes[name]

    def evaluate(self, expressions):
        if isinstance(expressions, str):
            expressions = [expressions]

        if self.notation == "INFIX":
            expressions = infixconverter(expressions)

        for expression in expressions:
            evaluate_equation(expression, self.dataframes)

    def load(self, filepath):
        self.notation = load_file(
            filepath,
            self.dataframes,
            self.notation
        )