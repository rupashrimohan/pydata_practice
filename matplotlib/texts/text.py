import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-1.5, 1.5, 30)
px = 0.8
py = px**2

plt.plot(x, x**2, "b-", px, py, "ro")
# Basic Text
plt.text(
    0, 1.5, "Square Function", fontsize=16, color="blue", horizontalalignment="center"
)

# Text near red dot
plt.text(px - 0.08, py, "Beautiful point", ha="right", weight="heavy")

plt.show()
