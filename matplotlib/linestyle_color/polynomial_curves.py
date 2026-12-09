import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-1.4, 1.4, 30)
plt.plot(x, x, "r--", x, x**2, "g:", x, x**3, "b^")
plt.show()
