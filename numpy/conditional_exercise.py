import numpy as np

# Bitwise condition
arr = np.array([10, 25, 40, 55, 70])
mask = (arr > 20) & (arr < 60)
print(mask)

# Boolean mask
new_arr = arr[(arr > 20) & (arr < 60)]
print(new_arr)

# np.where
scores = np.array([85, 42, 73, 58, 91])
score_result = np.where(scores > 60, "Pass", "Fail")
print(score_result)

clipped_values = np.where(scores > 80, 80, scores)
print(clipped_values)


# Summary Checks
data = np.array([5, 12, 18, 24])

print(f"Sum - {np.sum(data>15)}")
print(f"Any - {np.any(data<2)}")
print(f"All - {np.all(data>15)}")


# XOR Exclusive OR, excludes when both condition are true
is_logged_in = np.array([True])
is_guest = np.array([True])

# OR
value_or = is_logged_in | is_guest
print(f"OR --> {value_or}")

# XOR Exclusive OR
value_xor = is_logged_in ^ is_guest
print(f"XOR --> {value_xor}")

print("Another scenario")
is_logged_in = np.array([True])
is_guest = np.array([False])

# OR
value_or = is_logged_in | is_guest
print(f"OR --> {value_or}")

# XOR Exclusive OR
value_xor = is_logged_in ^ is_guest
print(f"XOR --> {value_xor}")
