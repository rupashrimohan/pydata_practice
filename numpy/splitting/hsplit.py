import numpy as np

arr = np.arange(24).reshape(4, 6)

# hsplit split the arrays along axis 1 in 2D column wise
h_top, h_bottom = np.hsplit(arr, 2)
print("hsplit\n", arr)
print("h_top array\n :", h_top, "\n h_top shape :", h_top.shape)
print("h_bottom array\n :", h_bottom, "\n h_bottom shape :", h_bottom.shape)

# we can either split the array into (4,1) or (4,2) or (4,3)

# for unequal parts use array_split along axis 1
splits = np.array_split(arr, 3, axis=1)
print("\nArray split along axis 1")
print("Split One :\n", splits[0], "\nSplit One shape :", splits[0].shape)
print("Split Two :\n", splits[1], "\nSplit Two shape :", splits[1].shape)
print("Split Three :\n", splits[2], "\nSplit Three shape :", splits[2].shape)


# Pass col indices
p1, p2, p3 = np.hsplit(arr, [1, 3])
print("\nColumn indices hsplit")
print("Part_1 [:,:1] :\n", p1, "\nPart_1 shape :", p1.shape)
print("Part_2 [:,1:3] :\n", p2, "\nPart_2 shape :", p2.shape)
print("Part_3 [:,3:] :\n", p3, "\nPart_3 shape :", p3.shape)
