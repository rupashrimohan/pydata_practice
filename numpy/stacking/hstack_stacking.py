import numpy as np

# Horizontal stacking

# 1D Vector
a = np.array([3, 4, 5])
b = np.array([2, 9, 0])

ab = np.hstack((a, b))
print("1D Vector hstack \n", ab)

# 2D Matrix
a_2d = np.array([[2, 3], [8, 9]])
b_2d = np.array([[5, 5], [0, 0]])

ab_2d = np.hstack((a_2d, b_2d))
print(
    "2D Matrix hstack \n",
    ab_2d,
    "\n Shape =",
    ab_2d.shape,
    "\n Dimension = ",
    ab_2d.ndim,
)

# 3D Tensor
a_3d = np.array([[[3, 4], [6, 6]], [[3, 3], [0, 0]]])
b_3d = np.array([[[2, 1], [4, 5]], [[3, 7], [8, 7]]])

ab_3d = np.hstack((a_3d, b_3d))
print(
    "3D Tensor hstack \n",
    ab_3d,
    "\n Shape =",
    ab_3d.shape,
    "\n Dimension = ",
    ab_3d.ndim,
)
