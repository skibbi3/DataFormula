import pandas as pd
import pytest
import numpy as np
from dataformula import DataFormula

from pandas.testing import assert_frame_equal, assert_series_equal

def test_maths():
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
            "Sin": np.sin([100])
        }
    )

    formula = DataFormula()
    formula.add_dataframe("Test", data)

    formula.evaluate(
        [
            "Test: Log = Value 10 LOG",
            "Test: LNEXP = Value LN EXP",
            "Test: Sqrt = Value SQRT",
            "Test: Root2 = Value 2 NROOT",
            "Test: Sin = Value SIN"
        ]
    )

    result = formula.get_dataframe("Test")
    assert_frame_equal(result, expected)
