import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(seed=42)
x, y = rng.random((2, 100))
plt.scatter(x, y)
plt.show()
