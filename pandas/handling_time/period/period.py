import pandas as pd

# month
p_month = pd.Period("2026-11", freq="M")
print("Period - Month:\n", p_month)

# Find start and end time
p_start = print("\nStartTime : ", p_month.start_time)
p_end = print("\nEndTime : ", p_month.end_time)

# Quarter
p_quarter = pd.Period("2026Q4", freq="Q")
print("\nLast Quarter of the year 2026")
print("\nQuarter StartTime : ", p_quarter.start_time)
print("\nQuarter EndTime : ", p_quarter.end_time)
