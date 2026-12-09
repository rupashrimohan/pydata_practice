import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-1.4, 1.4, 30)
fig, (ax1, ax2) = plt.subplots(2, 1)

ax1.plot(x, x**2)
ax1.set_title("Square")

ax2.plot(x, x**3)
ax2.set_title("Cube")

ax1.plot(x, -(x**2), "r--")
plt.show()
