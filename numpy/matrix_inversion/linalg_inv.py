import numpy.linalg as linalg
import numpy as np

m3 = np.array([[1, 2, 3], [5, 7, 11], [21, 29, 31]])
m3_inv = linalg.inv(m3)
print("m3_inv:\n", m3_inv)

# Verficitation m3 and its inverse m3 produces Identity Matrix
print("\nm3 @ m3_inv:\n", np.round(m3 @ m3_inv))
