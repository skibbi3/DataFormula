import pandas as pd
import pytest
from dataformula import DataFormula


def test_basic_arithmetic():
    data = pd.DataFrame({
        "A": [10, 20, 30],
        "B": [2, 4, 5],
    })

    df = DataFormula()
    df.add_dataframe("Test", data)

    df.evaluate([
        "Test: Addition = A B +",
        "Test: Subtraction = A B -",
        "Test: Multiplication = A B *",
        "Test: Division = A B /",
    ])

    result = df.get_dataframe("Test")

    assert result["Addition"].tolist() == [12, 24, 35]
    assert result["Subtraction"].tolist() == [8, 16, 25]
    assert result["Multiplication"].tolist() == [20, 80, 150]
    assert result["Division"].tolist() == pytest.approx([5, 5, 6])