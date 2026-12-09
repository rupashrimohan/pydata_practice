import numpy as np
import matplotlib.pyplot as plt


def plot_line(axis, slope, intercept, **kargs):
    """Plot the lines in the chart"""
    xmin, xmax = axis.get_xlim()
    plt.plot(
        [xmin, xmax], [(xmin * slope + intercept), (xmax * slope + intercept)], **kargs
    )


rng = np.random.default_rng(seed=42)
x = rng.standard_normal(1000)
y = 0.5 * x + 5 + rng.standard_normal(1000) * 2
plt.axis([-2.5, 2.5, -5, 15])
plt.scatter(x, y, alpha=0.2)
plt.plot(1, 0, "ro")
plt.vlines(1, -5, 0, color="red")
plt.hlines(0, -2.5, 1, color="red")
plot_line(axis=plt.gca(), slope=0.5, intercept=5, color="magenta")
plt.show()
