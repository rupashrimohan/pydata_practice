import pandas as pd

df_emp = pd.DataFrame(
    {
        "Department": [
            "Engineering",
            "Engineering",
            "Sales",
            "Sales",
            "Engineering",
            "Sales",
        ],
        "Gender": ["F", "M", "F", "M", "F", "M"],
        "Salary": [95000, 90000, 72000, 78000, 105000, 82000],
        "Bonus": [8000, 7500, 5000, 6000, 9000, 6500],
    }
)

df_pivot = df_emp.pivot_table(
    values="Salary", index="Department", columns="Gender", aggfunc="mean"
)
print(df_pivot)
