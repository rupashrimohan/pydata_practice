import numpy as np

arr = np.arange(24).reshape(4, 6)

# vsplit split along axis 0 (Row wise)
v_top, v_bottom = np.vsplit(arr, 2)
print("vsplit\n", arr)
print("v_top array\n :", v_top, "\n v_top shape :", v_top.shape)
print("v_bottom array\n :", v_bottom, "\n v_bottom shape :", v_bottom.shape)

# we can either split the array into (1,6) or (2,6) or (4,6)

# for unequal parts use array_split along axis 0
splits = np.array_split(arr, 3, axis=0)
print("\nArray split along axis 0")
print("Split One :\n", splits[0], "\nSplit One shape :", splits[0].shape)
print("Split Two :\n", splits[1], "\nSplit Two shape :", splits[1].shape)
print("Split Three :\n", splits[2], "\nSplit Three shape :", splits[2].shape)


# Pass row indices
p1, p2, p3 = np.vsplit(arr, [1, 3])
print("\nRow indexes vsplit")
print("Part_1 [:1,:] :\n", p1, "\nPart_1 shape :", p1.shape)
print("Part_2 [1:3,:] :\n", p2, "\nPart_2 shape :", p2.shape)
print("Part_3 [3:,:] :\n", p3, "\nPart_3 shape :", p3.shape)
