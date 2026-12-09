import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-1.4, 1.4, 30)
px = 0.8
py = px**2

plt.plot(x, x**2, "b-", px, py, "ro")

plt.annotate(
    "Beautiful point",
    xy=(px, py),
    xytext=(px - 1.3, py + 0.5),
    color="green",
    weight="heavy",
    fontsize=12,
    arrowprops=dict(facecolor="lightgreen", shrink=0.05),
)
plt.show()
