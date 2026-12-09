import numpy as np

print("1D Array")
a = np.arange(24)
print(a)
print(f"Rank = {a.ndim}")

print("2D Array")
b = a.reshape(6, 4)
print(b)
print(f"Rank = {b.ndim}")

print("3D Array")
c = a.reshape(3, 2, 4)
print(c)
print(f"Rank = {c.ndim}")


print("Ravel - 1D")
print(c.ravel())
