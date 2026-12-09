import pandas as pd

range = pd.date_range("2026-01-15", periods=3, freq="15d")
print(f"DateRange :\n", range)

# convert to Period
p = range.to_period("M")
print("\nConvert Range to Period based on Month:\n", p)

# convert back to tiemstamp
ts = p.to_timestamp()
print("\nTimeStamps: \n", ts)
