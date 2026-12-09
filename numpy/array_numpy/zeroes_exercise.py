import numpy as np

arr_float = np.zeros(5)
print(arr_float)

arr_int = np.zeros(5, dtype=int)
print(arr_int)

print("2 Dimensional Array")
arr_2D = np.zeros((3, 4))
print(arr_2D)
print(arr_2D[0, :])
print("slicing")
print(arr_2D[:, 2])

print(f"Rank = {arr_2D.ndim}")
print(f"Shape = {arr_2D.shape}")
print(f"Size = {arr_2D.size}")

print("N Dimensional Array")
arr_ND = np.zeros((2, 3, 4))
print(arr_ND)

print(f"Type of the array is : {type(arr_ND)}")
