import matplotlib.pyplot as plt

data = [1, 1.1, 1.8, 2, 2.1, 3.2, 3, 3, 3, 3]

plt.subplot(2, 1, 1)
plt.hist(data, bins=10, rwidth=0.8)

plt.subplot(2, 1, 2)
plt.hist(data, bins=[1, 1.5, 2, 2.5, 3], rwidth=0.95)
plt.xlabel("Value")
plt.ylabel("Frequency")

plt.show()
