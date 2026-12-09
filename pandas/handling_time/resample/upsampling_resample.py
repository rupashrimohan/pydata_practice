import pandas as pd
import numpy as np

# Upsampling -- move from low to high frequency -- from day to hours
dates = pd.date_range("2026-11-06", periods=3, freq="D")
print("Dates Sample: ", dates)
s = pd.Series([100, 200, 300], index=dates)

# resample as 12 hour
print(s.resample("12h").asfreq())

# ffill
print(s.resample("12h").ffill())

# Linear Interpolate
print(s.resample("12h").interpolate(method="linear"))
