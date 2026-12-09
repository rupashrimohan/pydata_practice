import numpy as np

arr = np.arange(20).reshape(4, 5)

new_arr = arr[np.ix_([0, 2], [1, 3])]

print("New Sub grid \n", new_arr)

# under hood

r, c = np.ix_([1, 2], [0, 3])

print("r shape: ", r.shape)
print("c shape: ", c.shape)

# Boolean mask Indexing

matrix = np.arange(12).reshape(4, 3)

row_mask = np.array([True, False, True, False])
col_mask = np.array([False, True, True])

reshape = matrix[np.ix_(row_mask, col_mask)]

print("Original Matrix\n", matrix)
print("Reshaped Matrix \n", reshape)
print("Shape - ", reshape.shape)
