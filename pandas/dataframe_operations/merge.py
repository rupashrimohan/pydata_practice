import pandas as pd

employees = pd.DataFrame(
    {
        "emp_id": [1, 2, 3, 4],
        "name": ["Alice", "Bob", "Charles", "David"],
        "dept_id": [10, 20, 10, 40],
    }
)

departments = pd.DataFrame(
    {"dept_id": [10, 20, 30], "dept_name": ["Engineering", "HR", "Sales"]}
)

# merge()
# inner join
inner = pd.merge(employees, departments, on="dept_id", how="inner")
print(f"Inner Join\n{inner}")
left = pd.merge(employees, departments, on="dept_id", how="left")
print(f"\nLeft Join\n{left}")
right = pd.merge(employees, departments, on="dept_id", how="right")
print(f"\nRight Join\n{right}")
outer = pd.merge(employees, departments, on="dept_id", how="outer")
print(f"\nOuter Join\n{outer}")
