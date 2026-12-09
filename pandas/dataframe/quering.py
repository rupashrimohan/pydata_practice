import pandas as pd

df_emp = pd.DataFrame(
    {
        "Name": ["Alice", "Bob", "Cherles", "David"],
        "Department": ["Engineering", "HR", "Accounts", "Engineering"],
        "Age": [28, 34, 25, 41],
        "Salary": [95000, 72000, 88000, 65000],
    }
)
print(f"Employees Dataframe\n{df_emp}")
# query using df.query()
# single
df_age_emp = df_emp.query("Age>40")
print(f"Quering Employees Dataframe with single condition Age\n{df_age_emp}")

# variable
min_salary = 90000
df_min_salary = df_emp.query("Salary>=@min_salary")
print(f"Querying Employees with minimum Salary\n{df_min_salary}")
