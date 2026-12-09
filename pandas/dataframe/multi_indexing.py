import pandas as pd
import numpy as np

df = pd.DataFrame(
    {
        "Region": ["North", "North", "South", "South"],
        "Year": [2025, 2026, 2025, 2026],
        "Sales": [120, 150, 90, 110],
        "Profit": [30, 45, 20, 25],
    }
)
df_multi = df.set_index(["Region", "Year"])
print("MultiIndexing\n", df_multi)

# Tuple as key and column values
d3 = pd.DataFrame(
    {
        ("public", "birthyear"): {
            ("paris", "alice"): 1990,
            ("paris", "bob"): 1789,
            ("london", "charles"): 1888,
        },
        ("public", "hobby"): {
            ("paris", "alice"): "Biking",
            ("paris", "bob"): "Dancing",
        },
        ("private", "weight"): {
            ("paris", "alice"): 68,
            ("paris", "bob"): 83,
            ("london", "charles"): 112,
        },
        ("private", "children"): {
            ("paris", "alice"): np.nan,
            ("paris", "bob"): 3,
            ("london", "charles"): 0,
        },
    }
)

print(d3)
# Dropping columns
d3.columns = d3.columns.droplevel(level=0)
print(d3)
