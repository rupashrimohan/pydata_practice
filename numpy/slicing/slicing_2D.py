import numpy as np

arr = np.arange(24).reshape(4, 6)

print(arr)

print(arr[1, 2])

print(arr[:, 2])

print(arr[1, :])  # [ 6  7  8  9 10 11]

print(arr[1:2, :])  # [[ 6  7  8  9 10 11]]
