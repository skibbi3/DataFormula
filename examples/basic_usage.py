import pandas as pd
from dataformula import DataFormula

# Define the loans dataframe
loans = pd.DataFrame({
    "Principal": [100000.0],
    "Rate": [0.06],
    "Term": [60],
})

dataform = DataFormula()
dataform.add_dataframe("Loans", loans)

dataform.evaluate(
    "Loans: MonthlyPayment = Principal Rate 12 / Term AMORT"
)

print(dataform.get_dataframe("Loans"))