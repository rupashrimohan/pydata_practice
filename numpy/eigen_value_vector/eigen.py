import numpy as np

A = np.array([[4.0, 1.0], [2.0, 3.0]])

eigenvalues, eigenvectors = np.linalg.eig(A)

print("eigenvalues:\n", eigenvalues)

print("eigenvectors:\n", eigenvectors)
