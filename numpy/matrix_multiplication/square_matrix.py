import numpy as np

matrix_one = np.array([[1, 2], [3, 4]])
matrix_two = np.array([[5, 6], [7, 8]])

square_product = matrix_one @ matrix_two

print("Square Matrix Result")
print(square_product)
print(
    "Square Matrix Shape :",
    matrix_one.shape,
    "@",
    matrix_two.shape,
    "=",
    square_product.shape,
)
