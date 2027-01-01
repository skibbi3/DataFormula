import pandas as pd
from dataformula import DataFormula

# Define the dataframe
data = pd.DataFrame({
    "A": [10, 20, 30],
    "B": [2, 4, 5],
})

# Initialise the DataFormula object
df = DataFormula()

# Set the notation (default is RPN)
df.add_notation("INFIX")

# Add the dataframe to the DataFormula
df.add_dataframe("Test", data)

# Create a list of strings with DataFormula instructions
df_instructions = [
    "Test: Addition = A + B",
    "Test: Subtraction = A - B",
    "Test: Multiplication = A * B",
    "Test: Division = A / B",
]

# Evaluate the instructions
df.evaluate(df_instructions)

# Retrieve the resulting dataframe
result = df.get_dataframe("Test")

# Further manipulation in Python as necessary
print(df.get_dataframe("Test"))