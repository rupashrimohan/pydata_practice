import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(seed=42)

plt.hist(
    rng.random(1000),
    density=True,
    bins=100,
    histtype="step",
    color="blue",
    label="rand",
)
plt.hist(
    rng.standard_normal(1000),
    density=True,
    bins=100,
    histtype="step",
    color="red",
    label="randn",
)
plt.axis([-2.5, 2.5, 0, 1.1])
plt.legend(loc="upper left")
plt.xlabel("Value")
plt.ylabel("Density")
plt.title("Random Distributions")

plt.show()
