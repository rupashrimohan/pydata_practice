import numpy as np

arr3d = np.arange(60).reshape(3, 4, 5)

print("3D Array\n", arr3d)

sheets = arr3d[[2, 0]]
print("Sheets\n", sheets)


# Coordinates
z_idx = [0, 2, 1]  # Axis 0 (Sheets)
y_idx = [1, 3, 2]  # Axis 1 (Rows)
x_idx = [4, 0, 2]  # Axis 2 (Columns)

points = arr3d[z_idx, y_idx, x_idx]
print("Coordinate points\n", points)
print(points.shape)

# Across ALL sheets (:), take rows 0 and 3, and ALL columns (:)
sub = arr3d[:, [0, 3], :]
print("Slicing with Fancy\n", sub, sub.shape)


# Extracting 3D cube

sub_cube = arr3d[np.ix_([0, 2], [1, 3], [0, 2, 4])]
print("3D cube \n", sub_cube, sub_cube.shape)
