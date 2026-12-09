import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-1.4, 1.4, 30)

# Figure 1 with two subplots
plt.figure(1)
plt.subplot(2, 1, 1)
plt.plot(x, x**2)
plt.title("Square and Cube")

plt.subplot(2, 1, 2)
plt.plot(x, x**3)

# create figure 2
plt.figure(2, figsize=(10, 5))
plt.plot(x, x**4)
plt.title("y = x^4")

# switch back to fig 1
plt.figure(1)
plt.subplot(2, 1, 1)
plt.plot(x, -(x**2), "r--")

plt.show()
