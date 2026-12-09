import numpy as np


def my_function(z, y, x):
    """Created an ndarray using the function"""
    return x + 10 * y + 100 * z


arr = np.fromfunction(my_function, (3, 2, 10))
print(arr)
