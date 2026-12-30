import numpy as np


def _mode(values):

    values = values[~np.isnan(values)]

    if len(values) == 0:
        return np.nan

    unique, counts = np.unique(values, return_counts=True)

    return unique[np.argmax(counts)]


OPERATIONS = {
    "SUM": np.nansum,
    "PRODUCT": np.nanprod,
    "MIN": np.nanmin,
    "MAX": np.nanmax,
    "MEDIAN": np.nanmedian,
    "MEAN": np.nanmean,
    "MODE": _mode
}


def _calculate(series, window, operation, cumulative=False):

    values = np.asarray(series, dtype=float)

    if not cumulative:

        if isinstance(window, bool) or not float(window).is_integer():
            raise ValueError("Window size must be a positive integer")

        window = int(window)

        if window < 1:
            raise ValueError("Window size must be a positive integer")

    function = OPERATIONS[operation]

    result = []

    for i in range(len(values)):

        if cumulative:
            start = 0
        else:
            start = max(0, i - window + 1)

        current_window = values[start:i + 1]

        result.append(function(current_window))

    return np.array(result)


# Fixed windows

def window_sum(series, window):
    return _calculate(series, window, "SUM")


def window_product(series, window):
    return _calculate(series, window, "PRODUCT")


def window_min(series, window):
    return _calculate(series, window, "MIN")


def window_max(series, window):
    return _calculate(series, window, "MAX")


def window_median(series, window):
    return _calculate(series, window, "MEDIAN")


def window_mean(series, window):
    return _calculate(series, window, "MEAN")


def window_mode(series, window):
    return _calculate(series, window, "MODE")


# Cumulative windows

def cumulative_sum(series):
    return _calculate(series, None, "SUM", cumulative=True)


def cumulative_product(series):
    return _calculate(series, None, "PRODUCT", cumulative=True)


def cumulative_min(series):
    return _calculate(series, None, "MIN", cumulative=True)


def cumulative_max(series):
    return _calculate(series, None, "MAX", cumulative=True)


def cumulative_median(series):
    return _calculate(series, None, "MEDIAN", cumulative=True)


def cumulative_mean(series):
    return _calculate(series, None, "MEAN", cumulative=True)


def cumulative_mode(series):
    return _calculate(series, None, "MODE", cumulative=True)