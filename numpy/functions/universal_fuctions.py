import numpy as np

arr = np.array([[-2.5, 3.1, 7.0], [10, 11, 12]])
print(np.square(arr))

for func in (
    np.abs,
    np.sqrt,
    np.exp,
    np.log,
    np.sign,
    np.ceil,
    np.modf,
    np.isnan,
    np.cos,
):
    print("\n", func.__name__)
    print(func(arr))

# Binary Functions

a = np.array([1, -2, 3, 4])
b = np.array([2, 8, -1, 7])

print(f"Add --> {np.add(a, b)}")

print("Greater --> ", np.greater(a, b))

print("Maximum -->", np.maximum(a, b))

print("CopySign -->", np.copysign(a, b))
