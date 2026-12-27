# DataFormula
DataFormula is a simple expression language used to define calculations on Pandas DataFrames in Python.

Instructions first define the table they are operating on, the new column being defined (the target), and the expression in **Reverse Polish notation**. e.g.

```
Loans: MonthlyPayment = Principal Rate 12 / Term AMORT
```

The language supports:

* Arithmetic operators: addition, subtraction, multiplication, division and exponentiation.
* Unary operators: negation, absolute value and trigonometric functions.
* Functions: predefined functions that perform more complex calculations.
* Numeric literals: constant values can be included directly in expressions.
* Sequential calculations: instructions can reference columns created by earlier instructions.
* Defining data tables: through the `MANUAL` function. Any other means of definition must be done in Python.

It does not currently support:

* Loading a file of instructions: currently, it needs to be strings.
* Manipulating tables: including joins and groupings.

To avoid arbitrary code execution, DataFormula will not support user-defined functions. Feel free to contribute useful functions to the repo.

See `examples/basic_usage.py` for an example.

## Build instructions
Create venv and initialise UV then run

```
uv run build
```