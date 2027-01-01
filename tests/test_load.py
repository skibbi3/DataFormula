import pandas as pd
import pytest
from dataformula import DataFormula

def test_create_frame():
    dataform = DataFormula()

    dataform.load("./tests/scripts/loadfile.df")

    result = dataform.get_dataframe("Loans")

    assert result["Date"].tolist() == [1, 2, 3, 4, 5]
    assert result["Value"].tolist() == [100, 100, 100, 100, 100]
    assert result["Rate"].tolist() == [0.05, 0.05, 0.05, 0.05, 0.05]
    assert result["Product"].tolist() == [x * y for x, y in zip (result["Value"].tolist(), result["Rate"].tolist())]
    assert result["DoubleProduct"].tolist() == [2 * x for x in result["Product"].tolist()]
    assert result["MinusDoubleProduct"].tolist() == [-x for x in result["DoubleProduct"].tolist()]

def test_create_frame_infix():
    dataform = DataFormula()

    dataform.load("./tests/scripts/loadfile_infix.df")

    result = dataform.get_dataframe("Loans")

    assert result["Date"].tolist() == [1, 2, 3, 4, 5]
    assert result["Value"].tolist() == [100, 100, 100, 100, 100]
    assert result["Rate"].tolist() == [0.05, 0.05, 0.05, 0.05, 0.05]
    assert result["Product"].tolist() == [x * y for x, y in zip (result["Value"].tolist(), result["Rate"].tolist())]
    assert result["DoubleProduct"].tolist() == [2 * x for x in result["Product"].tolist()]
    assert result["MinusDoubleProduct"].tolist() == [-x for x in result["DoubleProduct"].tolist()]