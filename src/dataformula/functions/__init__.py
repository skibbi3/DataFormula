from dataformula.functions.financial import amort
from dataformula.functions.general import manual

FUNCTIONS = {
    "AMORT": {
        "function": amort,
        "arity": 3,
    },
    "MANUAL": {
        "function": manual,
        "arity": None,
    },
}

__all__ = ["FUNCTIONS"]