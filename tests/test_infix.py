import pandas as pd
import numpy as np
import pytest
from dataformula import DataFormula
from pandas.testing import assert_frame_equal

def test_basic_arithmetic_infix():
    data = pd.DataFrame({
        "A": [10, 20, 30],
        "B": [2, 4, 5],
    })

    df = DataFormula()
    df.add_notation("INFIX")
    df.add_dataframe("Test", data)

    df.evaluate([
        "Test: Addition = A + B",
        "Test: Subtraction = A - B",
        "Test: Multiplication = A * B",
        "Test: Division = A / B",
    ])

    result = df.get_dataframe("Test")

    assert result["Addition"].tolist() == [12, 24, 35]
    assert result["Subtraction"].tolist() == [8, 16, 25]
    assert result["Multiplication"].tolist() == [20, 80, 150]
    assert result["Division"].tolist() == pytest.approx([5, 5, 6])

def test_maths_infix():
    data = pd.DataFrame(
        {
            "Value": [100]
        }
    )

    expected = pd.DataFrame(
        {
            "Value": [100],
            "Log": [2.0],
            "LNEXP": [100.0],
            "Sqrt": [10.0],
            "Root2": [10.0],
            "Sin": np.sin([100]),
        }
    )

    expected["All"] = expected["Log"] + expected["LNEXP"] + expected["Sqrt"] + expected["Root2"] + expected["Sin"]

    formula = DataFormula()
    formula.add_notation("INFIX")
    formula.add_dataframe("Test", data)

    formula.evaluate(
        [
            "Test: Log = LOG(Value, 10)",
            "Test: LNEXP = EXP(LN(Value))",
            "Test: Sqrt = SQRT(Value)",
            "Test: Root2 = NROOT(Value, 2)",
            "Test: Sin = SIN(Value)",
            "Test: All = LOG(Value, 10) + EXP(LN(Value)) + SQRT(Value) + NROOT(Value, 2) + SIN(Value)"
        ]
    )

    result = formula.get_dataframe("Test")
    assert_frame_equal(result, expected)

def test_fixed_window_functions_infix():

    data = pd.DataFrame({
        "A": [1, 2, 3, 4, 5]
    })

    df = DataFormula()
    df.add_notation("INFIX")
    df.add_dataframe("Test", data)

    df.evaluate([
        "Test: WindowSum = WINSUM(A, 3)",
        "Test: WindowProduct = WINPRODUCT(A, 3)",
        "Test: WindowMin = WINMIN(A, 3)",
        "Test: WindowMax = WINMAX(A, 3)",
        "Test: WindowMedian = WINMEDIAN(A, 3)",
        "Test: WindowMean = WINMEAN(A, 3)",
        "Test: WindowMode = WINMODE(A, 3)",
    ])

    result = df.get_dataframe("Test")

    assert result["WindowSum"].tolist() == [1, 3, 6, 9, 12]
    assert result["WindowProduct"].tolist() == [1, 2, 6, 24, 60]
    assert result["WindowMin"].tolist() == [1, 1, 1, 2, 3]
    assert result["WindowMax"].tolist() == [1, 2, 3, 4, 5]
    assert result["WindowMedian"].tolist() == [1, 1.5, 2, 3, 4]
    assert result["WindowMean"].tolist() == [1, 1.5, 2, 3, 4]
    assert result["WindowMode"].tolist() == [1, 1, 1, 2, 3]