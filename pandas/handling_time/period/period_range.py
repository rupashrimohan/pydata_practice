import pandas as pd

# Quarter
p_range = pd.period_range("2026Q1", periods=8, freq="Q")
print(f"\nPrinting 8 periods of Quarter :\n{p_range}")

# month
pr = pd.period_range(start="2026-01", end="2026-06", freq="M")
print(f"\nPrinting Monthly periods between start and end :\n", pr)
