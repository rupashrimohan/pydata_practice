import pandas as pd

p = pd.Period("2026", freq="Y")

print(p)
print(
    f"Starting Month of {p} is {p.asfreq("M", how="start")}\nEnding month of {p} is {p.asfreq("M", how="end")} "
)
