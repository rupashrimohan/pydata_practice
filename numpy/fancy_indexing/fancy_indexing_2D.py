import numpy as np

arr = np.arange(20).reshape(4, 5)
print("Original Array")
print(arr)

# Select Row 3, Row 0, and Row 2 (reordered)
selected_rows = arr[[3, 0, 2]]
print("Selecetd Rows")
print(selected_rows)

# Coordinates / Pairwise Indexing
rows_idx = [2, 3, 0, 1]
cols_idx = [0, 1, 3, 2]

arr_coord = arr[rows_idx, cols_idx]
print("Coordinate Indexing")
print(arr_coord)

# create a Grid 2x2
r_idx = np.array([0, 2]).reshape(2, 1)
c_idx = np.array([2, 1])

sub_grid = arr[r_idx, c_idx]
print("SubGrid")
print(sub_grid)

# Combine Fancy Index with slicing
result = arr[[1, 3], 2:5]
print("Fancy with Slicing --> \n", result)

res = arr[:, [-1, 2, -1]]
print("Fancy with Slicing --> \n", res)

# In-place modification
arr[[1, 3], [2, 4]] = -99
print("Modify --> ", arr)
