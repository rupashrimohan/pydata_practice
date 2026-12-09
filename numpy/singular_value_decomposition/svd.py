import numpy as np

# Feature matrix: 3 samples, 2 features
X = np.array([[1.0, 2.0], [2.0, 3.0], [1.5, 1.0]])

U, s, Vt = np.linalg.svd(X, full_matrices=True)

print("U :\n", U, "\nU Shape:", U.shape)
print("\nSingular Value s: ", s, "\nSingular value shape: ", s.shape)
print("\nVt :\n", Vt, "\nVt Shape:", Vt.shape)
