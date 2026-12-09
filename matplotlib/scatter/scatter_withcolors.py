import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(seed=42)
for color in ["red", "green", "blue"]:
    n = 100
    x, y, scale = rng.random((3, 100))
    # scale determines the size of each shot
    scale = 500 * scale**5
    plt.scatter(x, y, s=scale, c=color, alpha=0.3, edgecolors="blue")

plt.show()
