import numpy as np
import pandas as pd

def amort(principal, rate, periods):

    # Check index consistency
    if not principal.index.equals(rate.index):
        raise ValueError("Mismatched indices")

    if not principal.index.equals(periods.index):
        raise ValueError("Mismatched indices")

    # Validate inputs
    if (periods <= 0).any():
        raise ValueError("Periods must be greater than zero")

    if (rate <= -1).any():
        raise ValueError("Rate must be greater than -100%")

    # Calculate repayment
    payment = np.where(
        rate == 0,
        principal / periods,
        (principal * rate) /
        (1 - np.power(1 + rate, -periods))
    )

    return pd.Series(
        payment,
        index=principal.index
    )