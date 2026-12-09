import numpy as np

tensor = np.arange(24).reshape(2, 3, 4)  # 4 channels deep

# dsplit split the array along axis 2
d1, d2 = np.dsplit(tensor, 2)  # split into 2 depth

print("Tensor:\n", tensor)
print("\nDepth 1:\n", d1, "\nDepth 1 Shape: ", d1.shape)
print("\nDepth 2:\n", d2, "\nDepth 2 Shape: ", d2.shape)
