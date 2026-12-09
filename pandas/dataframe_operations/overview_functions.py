import pandas as pd
import numpy as np

df_people = pd.DataFrame(
    {
        "Name": ["Alice", "Bob", "Charles", "Diana", "Eve"],
        "Department": ["Engineering", "HR", "Engineering", "Sales", "HR"],
        "Age": [28, 34, 25, 41, np.nan],
        "Salary": [95000, 72000, 88000, 65000, 78000],
    }
)

# Preview the first 3 rows
print(f"Head function:\n{df_people.head(3)}")

# Check dimension
print(f"\nDimension:\n{df_people.shape}")

# Inspect structure of DF its datatype, non null counts
print("\nInspect structure:")
df_people.info()

# Describe
print("\nDescribe:", df_people.describe())
