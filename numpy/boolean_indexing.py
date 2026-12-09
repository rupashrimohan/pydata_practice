import numpy as np

houses = np.array([[1200, 2, 250], [2400, 4, 520], [1800, 3, 380], [3100, 5, 710]])


# Row condition
expensive_mask = houses[:, 2] > 300
print(expensive_mask)
expensive_houses = houses[expensive_mask]
print("Expensive houses\n", expensive_houses)


# matrix condition creates 1D vector
matrix = np.array([-5, 12, -3, 20, 8])
matrix[matrix < 0] = 0
print("Matrix", matrix)

# 2D
arr = np.arange(48).reshape(4, 12)
print("Array 2D\n", arr)

row_idx = np.array([True, False, True, False])
print("Boolean Index across row --> ", row_idx, "\n", arr[row_idx, :])

col_idx = np.array([False, True, False] * 4)
print("Boolean Index acroos col --> ", col_idx, "\n", arr[:, col_idx])
