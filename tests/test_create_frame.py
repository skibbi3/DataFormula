import pandas as pd
import pytest
from dataformula import DataFormula

def test_create_frame():
    dataform = DataFormula()

    dataform.evaluate([
        "Loans: Date = 1 2 3 4 5 MANUAL",
        "Loans: Value = 100 200 300 400 500 MANUAL",
        "Loans: Rate = 0.05 0.05 0.05 0.05 0.05 MANUAL",
        "Loans: Product = Value Rate *"
    ])

    result = dataform.get_dataframe("Loans")

    assert result["Date"].tolist() == [1, 2, 3, 4, 5]
    assert result["Value"].tolist() == [100, 200, 300, 400, 500]
    assert result["Rate"].tolist() == [0.05, 0.05, 0.05, 0.05, 0.05]
    assert result["Product"].tolist() == [x * y for x, y in zip (result["Value"].tolist(), result["Rate"].tolist())]
