import numpy as np

rng = np.random.default_rng(seed=42)

print("random")
random_one = rng.random((3, 2))
print(f"random_one {random_one}")

print("standard_normal")
stand_normal = rng.standard_normal((3, 2))
print(stand_normal)

print("integers")
int_fun = rng.integers(10, 20, (4, 4))
print(int_fun)

print("permutation")
perm = rng.permutation(20)
print(perm)
