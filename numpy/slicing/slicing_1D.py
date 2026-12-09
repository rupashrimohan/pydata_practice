import numpy as np

arr = np.array([3, 5, 13, 4, 6, 9])

print("arr[5] =", arr[5])
print("arr[-1] =", arr[-1])
print("arr[-2] =", arr[-2])

print("Slicing")
print("arr[2:4] = ", arr[2:4])
# start:stop:step
print("arr[2:5:2] = ", arr[2:5:2])
print("arr[5:1:-1] = ", arr[5:1:-1])
print("arr[::2] = ", arr[::2])


# Modify
arr[3] = 99
print(arr)

arr[1:4] = [88]
print(arr)

# Delete
# we cannot delete the ndArray using slicing since the slicing is just the view that points to teh original memory buffer

arr_one = np.array([10, 20, 30, 40, 50])

new_arr = np.delete(arr_one, np.s_[1:3])
print(new_arr)
print(arr_one)
