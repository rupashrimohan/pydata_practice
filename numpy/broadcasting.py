import numpy as np

data = np.array([[1, 2, 3], [2, 5, 7], [8, 2, 3], [8, 3, 8]])  # shape (4,3)
mean = data.mean(axis=0)

centered_data = data - mean

print(f"centered_data shape = {centered_data.shape}")
print(centered_data)

# Column vector + Row vector
x = np.array([10, 20, 30])
y = np.array([1, 2])

# reshape
x_col = x.reshape(3, 1)
y_row = y.reshape(1, 2)

result = x_col + y_row
print(f"Result Shape : {result.shape}")
print(result)


# Incompatible shapes
matrix = np.ones((4, 3))
vector = np.array([1, 2, 3, 4])

try:
    add_result = matrix + vector
except ValueError as e:
    print("Broadcasting failed:")
    print(e)
else:
    print(add_result)
