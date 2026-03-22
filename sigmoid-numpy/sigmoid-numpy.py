import numpy as np

def sigmoid(x):
    arr = np.asarray(x, dtype=float)
    arr = np.exp(-arr)
    arr = 1 / (1 + arr)
    return arr

    