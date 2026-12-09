import pandas as pd
import matplotlib.pyplot as plt

# timedelta_range --> duration or timespans
# A range of 15 minute increment for one hour
td = pd.timedelta_range(start="0 hours", end="1 hour", freq="15min")
print("\nTimedeltaIndex")
print(td)

# using date_range as an index label in series
dates = pd.date_range("2026-01-01", periods=5, freq="D")
s = pd.Series([10, 15, 20, 25, 30], index=dates)
print("\nIndexlabel as dates")
print(s)
s.plot(kind="bar")
plt.grid(True)
# plt.show()
