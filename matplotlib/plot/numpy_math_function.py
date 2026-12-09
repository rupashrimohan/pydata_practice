import numpy as np
import matplotlib.pyplot as plt

# for numpy array we can apply the exponential directly
x = np.linspace(-2, 2, 500)
y = x**2

plt.plot(x, y)
plt.show()


# for normal python list we have to aplly the exponential rule using the list comprehension
x = [1, 2, 3, 4]
y = [n**2 for n in x]
print(y)
