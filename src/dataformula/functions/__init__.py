from dataformula.functions.financial import amort

FUNCTIONS = {
    "AMORT": {
        "function": amort,
        "arity": 3,
    },
}

__all__ = ["FUNCTIONS"]