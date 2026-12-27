import pandas as pd
from dataformula import DataFormula

dataform = DataFormula()

instructions = [
    "Loans: Date = 1 2 3 4 5 MANUAL",
    "Loans: Value = 100 100 100 100 100 MANUAL",
    "Loans: Rate = 0.05 0.05 0.05 0.05 0.05 MANUAL"
]

for line in instructions:
    dataform.evaluate(line)

print(dataform.get_dataframe("Loans"))