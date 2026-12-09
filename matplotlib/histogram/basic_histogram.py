import matplotlib.pyplot as plt

data = [1, 1.1, 1.8, 2, 2.1, 3.2, 3, 3, 3, 3]

fig, ax = plt.subplots()

ax.hist(data, bins=5, rwidth=0.8, edgecolor="black")
ax.set_title("Basic Histogram")
ax.set_xlabel("Value")
ax.set_ylabel("Frequency(count)")
ax.grid(axis="y", alpha=0.5)
plt.legend()
plt.show()
