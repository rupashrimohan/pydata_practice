import pandas as pd

p = pd.Period("2026-02", freq="M")

# Add two months
print(f"Add two months to {p} is : {p+2}")

p_year = pd.Period("2026", freq="Y")

# Add two years
print(f"\nAdd two years to {p_year} is : {p_year+2}\n")
