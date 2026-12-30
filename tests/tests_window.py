import pandas as pd
import pytest

from dataformula import DataFormula


def test_fixed_window_functions():

    data = pd.DataFrame({
        "A": [1, 2, 3, 4, 5]
    })

    df = DataFormula()
    df.add_dataframe("Test", data)

    df.evaluate([
        "Test: WindowSum = A 3 WINSUM",
        "Test: WindowProduct = A 3 WINPRODUCT",
        "Test: WindowMin = A 3 WINMIN",
        "Test: WindowMax = A 3 WINMAX",
        "Test: WindowMedian = A 3 WINMEDIAN",
        "Test: WindowMean = A 3 WINMEAN",
        "Test: WindowMode = A 3 WINMODE",
    ])

    result = df.get_dataframe("Test")

    assert result["WindowSum"].tolist() == [1, 3, 6, 9, 12]
    assert result["WindowProduct"].tolist() == [1, 2, 6, 24, 60]
    assert result["WindowMin"].tolist() == [1, 1, 1, 2, 3]
    assert result["WindowMax"].tolist() == [1, 2, 3, 4, 5]
    assert result["WindowMedian"].tolist() == [1, 1.5, 2, 3, 4]
    assert result["WindowMean"].tolist() == [1, 1.5, 2, 3, 4]
    assert result["WindowMode"].tolist() == [1, 1, 1, 2, 3]


def test_cumulative_window_functions():

    data = pd.DataFrame({
        "A": [1, 2, 3, 4, 5]
    })

    df = DataFormula()
    df.add_dataframe("Test", data)

    df.evaluate([
        "Test: CumulativeSum = A CUMSUM",
        "Test: CumulativeProduct = A CUMPRODUCT",
        "Test: CumulativeMin = A CUMMIN",
        "Test: CumulativeMax = A CUMMAX",
        "Test: CumulativeMedian = A CUMMEDIAN",
        "Test: CumulativeMean = A CUMMEAN",
        "Test: CumulativeMode = A CUMMODE",
    ])

    result = df.get_dataframe("Test")

    assert result["CumulativeSum"].tolist() == [1, 3, 6, 10, 15]
    assert result["CumulativeProduct"].tolist() == [1, 2, 6, 24, 120]
    assert result["CumulativeMin"].tolist() == [1, 1, 1, 1, 1]
    assert result["CumulativeMax"].tolist() == [1, 2, 3, 4, 5]
    assert result["CumulativeMedian"].tolist() == [1, 1.5, 2, 2.5, 3]
    assert result["CumulativeMean"].tolist() == [1, 1.5, 2, 2.5, 3]
    assert result["CumulativeMode"].tolist() == [1, 1, 1, 1, 1]


def test_window_size_of_one():

    data = pd.DataFrame({
        "A": [10, 20, 30]
    })

    df = DataFormula()
    df.add_dataframe("Test", data)

    df.evaluate([
        "Test: WindowSum = A 1 WINSUM",
        "Test: WindowMean = A 1 WINMEAN",
    ])

    result = df.get_dataframe("Test")

    assert result["WindowSum"].tolist() == [10, 20, 30]
    assert result["WindowMean"].tolist() == [10, 20, 30]


@pytest.mark.parametrize("window", [0, -1, 1.5, -2])
def test_invalid_window_size(window):

    data = pd.DataFrame({
        "A": [1, 2, 3]
    })

    df = DataFormula()
    df.add_dataframe("Test", data)

    with pytest.raises(ValueError):
        df.evaluate([
            f"Test: WindowSum = A {window} WINSUM"
        ])


def test_window_sum_with_missing_values():

    data = pd.DataFrame({
        "A": [1, float("nan"), 3, 4]
    })

    df = DataFormula()
    df.add_dataframe("Test", data)

    df.evaluate([
        "Test: WindowSum = A 2 WINSUM",
        "Test: WindowMean = A 2 WINMEAN",
    ])

    result = df.get_dataframe("Test")

    assert result["WindowSum"].tolist() == [1, 1, 3, 7]
    assert result["WindowMean"].tolist() == [1, 1, 3, 3.5]


def test_cumulative_and_fixed_windows_are_different():

    data = pd.DataFrame({
        "A": [1, 2, 3, 4, 5]
    })

    df = DataFormula()
    df.add_dataframe("Test", data)

    df.evaluate([
        "Test: FixedSum = A 3 WINSUM",
        "Test: CumulativeSum = A CUMSUM",
    ])

    result = df.get_dataframe("Test")

    assert result["FixedSum"].iloc[-1] == 12
    assert result["CumulativeSum"].iloc[-1] == 15