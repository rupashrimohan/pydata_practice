import matplotlib.pyplot as plt
import pandas as pd

df = pd.DataFrame(
    {
        "Month": ["Jan", "Feb", "Mar", "Apr"],
        "Sales": [120, 150, 140, 190],
        "Expenses": [80, 95, 90, 110],
    }
)

df.plot(
    kind="line",
    x="Month",
    y=["Sales", "Expenses"],
    marker="o",
    markersize=8,
    figsize=(8, 4),
    title="Monthly Sales vs. Expenses",
    ylabel="Amount ($)",
    grid=True,
)

plt.show()
