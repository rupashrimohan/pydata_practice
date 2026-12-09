import numpy as np

A = np.array([[1.0, 2.0], [2.0, 3.0], [1.5, 1.0]])

# Compute QR Decomposition
Q, R = np.linalg.qr(A)

print("Q shape:", Q.shape)
print("Q:\n", Q)

print("\nR shape:", R.shape)
print("R:\n", R)

# verify if A = QR
print("\nReconstruct A as \n", np.round(Q @ R, 4))

# Verify if Q has orthonormal columns (Q.T @ Q ≈ Identity)
print("\nQ.T @ Q:\n", np.round(Q.T @ Q, 4))

# solving the weights using Rw = Q.T y
y = np.array([140.0, 260.0, 170.0])

# finding optimal weights
w = np.linalg.solve(R, Q.T @ y)
print("\nOptimal Weights are:\n", w)
