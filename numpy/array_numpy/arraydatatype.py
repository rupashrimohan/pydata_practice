import numpy as np

i = np.arange(1, 5)
print(i.dtype, i)

f = np.arange(1.0, 5.0)
print(f.dtype, f)

ex = np.arange(1, 5, dtype=np.complex64)
print(ex.dtype, ex)

print("Size of each item")
print(i.itemsize)
print(f.itemsize)
print(ex.itemsize)
