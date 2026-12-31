import numpy as np

def logarithm(value, base):
    # Change of base formula
    return np.log(value)/np.log(base)

def nroot(value, base):
    # Inverse power
    return np.power(value, 1/base)