import numpy as np

# Non-singular matrix and inversible
A = np.array([[1.0, 2.0], [2.0, 3.0]])
print("det(A):", np.linalg.det(A))


# Singular Matrix and non inversible
B = np.array([[1.0, 2.0], [2.0, 4.0]])
print("det(B):", np.linalg.det(B))
