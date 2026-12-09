import pandas as pd

df_emp = pd.DataFrame(
    {
        "Name": ["Alice", "Bob", "Cherles", "David"],
        "Department": ["Engineering", "HR", "Accounts", "Engineering"],
        "Age": [28, 34, 25, 41],
        "Salary": [95000, 72000, 88000, 65000],
    }
)
print(f"\nEmployees DataFrame\n{df_emp}")
# Sorting Column Value
print("Sorting Column Value")
# sort single column in descending order
df_sorted = df_emp.sort_values(by="Salary", ascending=False)
print(f"\nEmployees sorted by Salary in Descending Order\n{df_sorted}")

# Sort Multiple Columns
df_multiple = df_emp.sort_values(by=["Department", "Salary"], ascending=[True, False])
print(f"\nEmployees sorted based on Department and Salary\n{df_multiple}")

# sort based on Index and Axis
print("\nSorting Index")
df_sort_rows = df_emp.sort_index()
print("\nSort based on row index\n", df_sort_rows)

df_sort_dsc = df_emp.sort_index(ascending=False)
print("\nSort based on row index descending\n", df_sort_dsc)

df_sort_column = df_emp.sort_index(axis=1)
print("\nSort based on row index\n", df_sort_column)
