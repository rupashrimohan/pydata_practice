import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-2, 2, 100)

# figure 1
plt.figure(1, figsize=(15, 10))
plt.subplot(1, 3, 1)
plt.plot(x, x**3)
plt.grid(True)
plt.title("Default ticks")


# Figure 2
ax = plt.subplot(1, 3, 2)
plt.plot(x, x**3)
ax.xaxis.set_ticks(np.arange(-2, 2, 1))
plt.grid(True)
plt.title("Manual ticks on x-axis")

# Figure 3
ax = plt.subplot(1, 3, 3)
plt.plot(x, x**3)
plt.minorticks_on()
ax.tick_params(axis="x", which="minor", bottom=False)
ax.xaxis.set_ticks([-2, 0, 1, 2])
ax.yaxis.set_ticks(np.arange(-5, 5, 1))
ax.yaxis.set_ticklabels(["min", -4, -3, -2, -1, 0, 1, 2, 3, "max"])
plt.grid(True)
plt.title("Manual ticks and tick labels\n(plus minor ticks) on the y-axis")
plt.show()
