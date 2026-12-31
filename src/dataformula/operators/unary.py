import operator
import numpy as np


UNARY_OPERATORS = {
    "NEG": operator.neg,
    "ABS": operator.abs,
    "MOD": operator.mod,
    "SQRT": np.sqrt,

    # e
    "LN": np.log,
    "EXP": np.exp,

    # Trigonometry
    "SIN": np.sin,
    "COS": np.cos,
    "TAN": np.tan,
    "ARCSIN": np.arcsin,
    "ARCCOS": np.arccos,
    "ARCTAN": np.arctan
}