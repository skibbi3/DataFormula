# DataFormula
DataFormula is a simple expression language used to define calculations on Pandas DataFrames in Python designed to be accelerate data modelling in Python. It can be used in-line or loaded from a file and edits in-memory, allowing the resultant dataframes to be further modified in Python.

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
* Loading files: through the `load` method. 

It does not currently support:

* Manipulating tables: including joins and groupings.
* Many mathematical functions: no functions outside those mentioned above.

To avoid arbitrary code execution, DataFormula will not support user-defined functions. Feel free to contribute useful functions to the repo.

See `examples/basic_usage.py` for an example.

## Usage

This package is not yet available on PyPI, to use it in UV, add the link to the latest wheel.

```
uv add https://github.com/skibbi3/DataFormula/releases/download/v0.3.0-alpha/dataformula-0.3.0-py3-none-any.whl
```