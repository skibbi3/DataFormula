import pandas as pd
from dataformula import DataFormula

data = pd.DataFrame({
    "Sales": [100, 150, 120, 180, 200, 170]
})

df = DataFormula()
df.add_dataframe("SalesData", data)

df.evaluate([
    "SalesData: RollingSum = Sales 3 WINSUM",
    "SalesData: RollingMean = Sales 3 WINMEAN",
    "SalesData: RollingMax = Sales 3 WINMAX",
    "SalesData: RunningSum = Sales CUMSUM",
    "SalesData: RunningMean = Sales CUMMEAN",
])

print(df.get_dataframe("SalesData"))