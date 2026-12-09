import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(seed=42)
data1 = rng.standard_normal(400)
data2 = rng.standard_normal(500) + 3
data3 = rng.standard_normal(450) + 6
data4a = rng.standard_normal(200) + 9
data4b = rng.standard_normal(100) + 10


plt.hist(data1, bins=5, color="g", alpha=0.75, histtype="bar", label="bat hist")
plt.hist(data2, color="b", alpha=0.65, histtype="stepfilled", label="stepfilled hist")
plt.hist(data3, color="r", histtype="step", label="step hist")
plt.hist(
    (data4a, data4b),
    color=("r", "m"),
    alpha=0.55,
    histtype="barstacked",
    label=("barstacked a", "barstacked b"),
)
plt.xlabel("Value")
plt.ylabel("Frequency(Count)")
plt.legend()
plt.grid(True)
plt.show()
