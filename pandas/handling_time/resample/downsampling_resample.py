import pandas as pd
import numpy as np

# Downsampling -- from high freq to low fre --- e.g. from hours to day
timestamps = pd.date_range("2026-01-11", periods=48, freq="h")
df = pd.DataFrame({"sales": np.random.randint(10, 50, size=48)}, index=timestamps)
print("DataFrame:", df)

# Downsample
daily_total = df.resample("D").sum()
daily_average = df.resample("D").mean()
print("\nDaily Total:", daily_total)
print("\nDaily Average:", daily_average)

daily_summary = df.resample("D").agg({"sales": ["sum", "mean", "max"]})
print("\nDaily Summary:", daily_summary)
