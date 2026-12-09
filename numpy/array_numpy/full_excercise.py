import numpy as np

print("Full Function")
arr_2D = np.full((3, 4), 5)
print(arr_2D)

arr_2D_pi = np.full((2, 3), np.pi)
print(arr_2D_pi)

print("Empty function")
arr_1 = np.empty((2, 4))
print(arr_1)

print("Array Function")
arr = np.array([[1, 2, 3, 4], [10, 20, 30, 40]])
print(arr)
