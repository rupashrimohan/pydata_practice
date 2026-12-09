import numpy as np

x = np.arange(10)
y = np.sin(x)

# saving mulptiple arrays
np.savez("archive.npz", features=x, targets=y)

# load
data = np.load("archive.npz")

print(data.files)
print(data["features"])
print(data["targets"])

data.close()
