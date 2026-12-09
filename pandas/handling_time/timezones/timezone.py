import pandas as pd

s = pd.Series(["2026-07-01 12:00:00", "2026-11-02 12:00:00"])
s = pd.to_datetime(s)

# Localize naive timestamps to UTC
s_utc = s.dt.tz_localize("UTC")
print("S_UTC:\n", s_utc)

# Convert from UTC to Newyork time
s_ny = s_utc.dt.tz_convert("America/New_York")
print("\nS_NY:\n", s_ny)


# To convert back to naive we have to pass none as an arg
s_naive = s_ny.dt.tz_localize(None)
print("\nS_Naive:\n", s_naive)


# Create timestamp based on timezone tz
timestamps = pd.date_range("2026-11-01", periods=3, freq="h", tz="Europe/London")
print("\nTimestamps:\n", timestamps)
