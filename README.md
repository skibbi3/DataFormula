# DataFormula
DataFormula is a domain-specific expression language that simplifies Python Pandas data modelling and makes it more auditable to non-technical stakeholders. 

It allows modellers to modify data frames through algebraic syntax operating on columns with a selection of operators without the Pandas "boilerplate" that is harder to follow for non-programmers. The runs within Python models (either as a hardcoded string or loaded from a script file) and modifies dataframes in memory, allowing for further use and manipulation in Python as desired.

```
NOTATION INFIX
Loans: MonthlyPayment = AMORT(Principal, Rate / 12, Term)
```

## Features
DataFormula supports:

* Arithmetic and unary operators
* Pre-defined functions
* Passing column names directly
* Sequential calculations
* Defining data tables through manual input
* Loading files

It also supports **Reverse Polish Notation**:

```
Loans: MonthlyPayment = Principal Rate 12 / Term AMORT
```

### Roadmap
Features necessary before Beta release:

- [ ] Table aggregations
- [ ] Table joins

### Exclusions
DataFormula has potential to augment modelling software by allowing users to provide their own scripts. Therefore, the following safety measures have been put in place:

* There will be no support for user-defined functions
* External data connections cannot be made
* Python functions cannot be called from DataFormula

## Usage

### Get started
This package is not available on PyPI, to use it in UV, add the link to the latest wheel.

```
uv add https://github.com/skibbi3/DataFormula/releases/download/v0.4.0-alpha/dataformula-0.4.0-py3-none-any.whl
```

### Basic usage
See the examples folder for examples on the basic usage of DataFormula.

The standard steps are:

1. Initialise the dataframe object
```python
data = pd.DataFrame({
    "A": [10, 20, 30],
    "B": [2, 4, 5],
})
```
2. Initialise the data formula object
```python
df = DataFormula()
```
3. Optional: set the notation (defaults to RPN)
```python
df.add_notation("INFIX")
```
4. Add the dataframes to the data formula object
```python
df.add_dataframe("Test", data)
```
5. Create a list with the instructions
```
df_instructions = [
    "Test: Addition = A + B",
    "Test: Subtraction = A - B",
    "Test: Multiplication = A * B",
    "Test: Division = A / B",
]
```
6. Evaluate the instructions
```
df.evaluate(df_instructions)
```
7. Retrieve results
```
result = df.get_dataframe("Test")
```
8. Further actions in Python if desired
```python
print(df.get_dataframe("Test"))
```

### Contributing
This is an open source project, please feel free to contribute optimisations, new features, and custom functions to DataFormula.