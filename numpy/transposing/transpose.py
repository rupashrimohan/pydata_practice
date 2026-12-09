import numpy as np

# 2D Matrix
matrix = np.array([[1, 2, 3], [4, 6, 7]])
m_transposed = matrix.T
print("Original Matrix\n", matrix, "\nOriginal Matrix Shape:", matrix.shape)
print("\nTransposed Matrix\n", m_transposed, "\nTransposed Shape:", m_transposed.shape)

# 3D Tensor
tensor = np.arange(24).reshape(2, 3, 4)
t_transposed = tensor.T
print("Original Tensor\n", tensor, "\nOriginal Tensor Shape:", tensor.shape)
print("\nTransposed Tensor\n", t_transposed, "\nTransposed Shape:", t_transposed.shape)

# swapAxes
s = np.swapaxes(tensor, 0, 2)
print("\nSwap Axes :", s.shape)

# 1D vector
vector = np.array([2, 3, 5, 9])
print("\nVector : ", vector)
print("\nTransposed Vector : ", vector.T)
print("Transposed Vector Shape :", vector.T.shape)
# Transpose 1D into 2D
# Reshape into a 2D column vector
col_v = vector.reshape(-1, 1)
# vector[:, np.newaxis]  # or reshape(-1, 1)
print("\nVector :\n", col_v)
print("Transposed Vector Shape :", col_v.shape)
