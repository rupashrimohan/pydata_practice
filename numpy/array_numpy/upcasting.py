import numpy as np

# int to float
arr = np.array([1, 2, 3, 4.5])
print(f"{arr.dtype} --> {arr}")

# Bool to int
arr_one = np.array([True, False, 4])
print(f"{arr_one.dtype} --> {arr_one}")


# int,float to string
arr_two = np.array([1, 2.5, "apple"])
print(f"{arr_two.dtype} --> {arr_two}")


# Upcasting using arithmetic operation
a = np.array([12, 34, 22], dtype=np.int32)
b = np.array([1.0, 4.3, 2.4], dtype=np.float32)

add = a + b
print(f"Add : {add.dtype} --> {add}")
