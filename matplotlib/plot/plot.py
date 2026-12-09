import matplotlib.pyplot as plt

# Plotting just the Y axis
plt.plot([3, 4, 2, 4, 6, 9])
plt.show()

# Plotting both X and Y axis
plt.plot([-3, -2, 5, 0], [1, 6, 4, 3])
plt.show()

# Plotting both X and Y along with axes
plt.plot([-3, -2, 5, 0], [1, 6, 4, 3])
plt.axis([-4, 6, 0, 7])
plt.show()
