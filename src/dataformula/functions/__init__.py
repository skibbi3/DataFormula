from dataformula.functions.financial import amort
from dataformula.functions.general import manual
from dataformula.functions.mathematical import (
    logarithm,
    nroot
)
from dataformula.functions.window import (
    window_sum,
    window_product,
    window_min,
    window_max,
    window_median,
    window_mean,
    window_mode,
    cumulative_sum,
    cumulative_product,
    cumulative_min,
    cumulative_max,
    cumulative_median,
    cumulative_mean,
    cumulative_mode
)

FUNCTIONS = {
    # Financial functions
    "AMORT": {"function": amort, "arity": 3},

    # General functions
    "MANUAL": {"function": manual, "arity": None},

    # Mathematical
    "LOG": {"function": logarithm, "arity": 2},
    "NROOT": {"function": nroot, "arity": 2},
    
    # Window functions
    "WINSUM": {"function": window_sum, "arity": 2},
    "WINPRODUCT": {"function": window_product, "arity": 2},
    "WINMIN": {"function": window_min, "arity": 2},
    "WINMAX": {"function": window_max, "arity": 2},
    "WINMEDIAN": {"function": window_median, "arity": 2},
    "WINMEAN": {"function": window_mean, "arity": 2},
    "WINMODE": {"function": window_mode, "arity": 2},

    # Cumulative functions
    "CUMSUM": {"function": cumulative_sum, "arity": 1},
    "CUMPRODUCT": {"function": cumulative_product, "arity": 1},
    "CUMMIN": {"function": cumulative_min, "arity": 1},
    "CUMMAX": {"function": cumulative_max, "arity": 1},
    "CUMMEDIAN": {"function": cumulative_median, "arity": 1},
    "CUMMEAN": {"function": cumulative_mean, "arity": 1},
    "CUMMODE": {"function": cumulative_mode, "arity": 1}
}

__all__ = ["FUNCTIONS"]