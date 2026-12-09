import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-1.4, 1.4, 30)
# subplot(rows,cols,position
plt.subplot(2, 2, 1)
plt.plot(x, x)
plt.subplot(2, 2, 2)
plt.plot(x, x**2)
plt.subplot(2, 1, 2)
plt.plot(x, x**3)

plt.show()
