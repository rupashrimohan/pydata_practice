import numpy as np

# saves single array into NumPy binary file (.npy)
arr = np.array([[1.5, 2.5, 3.5], [4.5, 5.5, 6.5]])

# saving array to disk
np.save("my_array.npy", arr)

# loading array from disk
loaded_arr = np.load("my_array.npy")
print(loaded_arr)
print("Shape:", loaded_arr.shape)
print("Dtype:", loaded_arr.dtype)
