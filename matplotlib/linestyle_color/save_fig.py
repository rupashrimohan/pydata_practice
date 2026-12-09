import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-1.4, 1.4, 30)
line1, line2, line3 = plt.plot(x, x, "g--", x, x**2, "r:", x, x**3, "b^")
line1.set_linewidth(3.0)
line2.set_dash_capstyle("round")
line3.set_alpha(0.2)
plt.show()
plt.savefig("my_polynomial_curve.png", transparent=True)
