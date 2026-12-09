import numpy as np

# (3,3)
A = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])

d = np.diag(A)
print("A:\n", A)
print("Diagonal Elements :", d)

# Vector
V = np.array([9, 7, 2])

d_v = np.diag(V)
print("Diagonal Matrix :\n", d_v)

# k=0 (main diagonal), k=1 (above the main diagonal), k=-1 (below the main diagonal)
A_k = np.diag(A, k=-1)
print("Diagonal Matrix with k:\n", A_k)


# trace = sum of all the elements along main diagonal
print("Trace via function :", np.trace(A))
print("Trace via methos :", A.trace())
