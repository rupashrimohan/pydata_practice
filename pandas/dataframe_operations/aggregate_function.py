import pandas as pd

df = pd.DataFrame(
    {
        "Department": ["Engineering", "Engineering", "HR", "HR", "Sales"],
        "Employee": ["Alice", "David", "Bob", "Eve", "Charlie"],
        "Salary": [95000, 65000, 72000, 78000, 88000],
        "Bonus": [8000, 5000, 4000, 4500, 6000],
    }
)

df_aggr = df.groupby("Department")["Salary"].mean()
print(df_aggr)
