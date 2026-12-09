import numpy as np

# Scalar Linear Equation Ax=b
A = np.array([[1.0, 2.0], [3.0, 4.0]])
b = np.array([5.0, 11.0])

x = np.linalg.solve(A, b)

print("x: ", x)
