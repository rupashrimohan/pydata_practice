import numpy as np

nmtx_one = np.array([[1, 2], [3, 4], [2, 3]])
nmtx_two = np.array([[5, 6], [7, 8]])

non_sqr_product = nmtx_one @ nmtx_two

print("Non Square Matrix Result")
print(non_sqr_product)
print(
    "Square Matrix Shape :",
    nmtx_one.shape,
    "@",
    nmtx_two.shape,
    "=",
    non_sqr_product.shape,
)
