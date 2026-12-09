import numpy as np

arr = np.arange(60).reshape(3, 4, 5)
print("3D Array \n", arr)


arr_2d = arr[0, ...]
print("2D Array \n", arr_2d, arr_2d.shape)


arr_2d1 = arr[..., 4]
print("2D Array \n", arr_2d1, arr_2d1.shape)

arr_2d2 = arr[0, ..., -1]
print("Vector \n", arr_2d2, arr_2d2.shape)
