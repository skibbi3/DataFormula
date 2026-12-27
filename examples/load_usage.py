import pandas as pd
from dataformula import DataFormula

dataform = DataFormula()
dataform.load("./examples/standalone.df")

print(dataform.get_dataframe("Loans"))