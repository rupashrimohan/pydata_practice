import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(seed=42)
x, y, scale = rng.random((3, 100))
# scale determines the size of each shot
scale = 500 * scale**5
plt.scatter(x, y, s=scale)
plt.show()
