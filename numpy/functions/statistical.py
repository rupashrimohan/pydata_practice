import numpy as np

a = np.array([[-2.5, 3.1, 7], [10, 11, 12]])
print(a)
print(f"Mean = {a.mean()}")

for func in (a.max, a.min, a.sum, a.prod, a.std, a.var):
    print(func.__name__, "=", func())

# sum based on axis
new_array = np.arange(24).reshape((2, 3, 4))
print("New ARRAY")
print(new_array)

print("Sum along axis = 0")
print(new_array.sum(axis=0))

print("Sum along axis = 1")
print(new_array.sum(axis=1))

print("Sum along axis = 2")
print(new_array.sum(axis=2))

print("Sum along axis tuple (0,2)")
print(new_array.sum(axis=(0, 2)))
