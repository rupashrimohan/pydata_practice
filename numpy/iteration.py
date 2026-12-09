import numpy as np

a = np.array([10, 20, 30])

for row in a:
    print(row)

for index, value in enumerate(a):
    print(index, value)

# 2D Array

arr_2d = np.arange(6).reshape(3, 2)

for row in arr_2d:
    print(row)
print("enumerate")
for index, value in enumerate(arr_2d):
    print(index, value)

# ndneumerate - returns a tuple of coordinates along the scaler value
print("ndenumerate in action")
for index, value in np.ndenumerate(arr_2d):
    print(index, value)

print("flat")
for val in arr_2d.flat:
    print(val)

# nditer

print("nditer function")
for a in np.nditer(arr_2d):
    print(a, end=" ")
print("\n")
for b in np.nditer(arr_2d, op_flags=["readwrite"]):
    b[...] = 2 * b
    print(b)

# Order C->Row. F->Column
mat = np.array([[10, 20, 30], [40, 50, 60]])

print("Order Row wise")
for x in np.nditer(mat, order="C"):
    print(x, end=" ")

print("\nOrder Column wise")
for x in np.nditer(mat, order="F"):
    print(x, end=" ")

# Coordinates using nditer
arr = np.arange(6).reshape(3, 2)

it = np.nditer(arr, flags=["multi_index"])

for x in it:
    print(f"Coordinates:{it.multi_index} Value:{x}")
