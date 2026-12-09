import pandas as pd
import matplotlib.pyplot as plt

# Specify start and end date - A sequence of multiple points in time
dr1 = pd.date_range(start="2026-01-01", end="2026-01-05", freq="D")
print("DatetimeIndex Range")
print(dr1)

# Specifying start and number of periods
dr2 = pd.date_range(start="2026-11-01 09:00", periods=4, freq="2h")
print("\nDatetimeIndex with Period")
print(dr2)
