import numpy as np
import matplotlib.pyplot as plt

radius = 1
theta = np.linspace(0, 2 * np.pi * radius, 1000)
plt.subplot(1, 1, 1, projection="polar")
plt.plot(theta, np.sin(5 * theta), "g-")
plt.plot(theta, 0.5 * np.cos(20 * theta), "b-")
plt.show()
