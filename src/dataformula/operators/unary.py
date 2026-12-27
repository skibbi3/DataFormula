import operator
import numpy as np


UNARY_OPERATORS = {
    "NEG": operator.neg,
    "ABS": operator.abs,
    "SIN": np.sin,
    "COS": np.cos,
    "TAN": np.tan,
}