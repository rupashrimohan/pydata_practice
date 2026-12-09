import numpy as np

arr = np.arange(12)
print("Array 1D : ", arr)
# split arrays into equal parts
parts = np.split(arr, 3)
for p in parts:
    print(p)
# raise Value error if the array can't be split into equal parts
# parts_error = np.split(arr, 5)
# for i in parts_error:
#   print(i)

# Array split splits the array into parts and hadnles uneven splits
parts_error = np.array_split(arr, 5)
print("\nArray Split")
for i in parts_error:
    print(i)

# Split based on Index position
arr_1 = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90])
p1, p2, p3 = np.split(arr_1, [2, 6])

print("\nSplit array based on cut index points")
print("part[2:]", p1)
print("part[2:6]", p2)
print("part[:6]", p3)
