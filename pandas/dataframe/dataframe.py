import pandas as pd

# Dataframe from dictionary of lists or Series
data = {
    "Name": ["Alice", "Bob", "Catherine"],
    "Age": [56, 22, 34],
    "Scores": [44, 55, 33],
}

d_f = pd.DataFrame(data)
print("DataFrame from the dictionay of List")
print(d_f)


# Dataframe from Dictionary of Series
people_dict = {
    "weight": pd.Series([65, 87, 55], index=["Alice", "Bob", "Charles"]),
    "birthyear": pd.Series(
        [1990, 1998, 1890], index=["Bob", "Charles", "Alice"], name="year"
    ),
    "children": pd.Series([0, 3], index=["Charles", "Bob"]),
    "hobby": pd.Series(["Biking", "Dancing"], index=["Bob", "Alice"]),
}
people = pd.DataFrame(people_dict)
print("Dataframe from Dictionary of Series")
print(people)


# Accessing Columns
print("Accessing Columns")
print(f"Accessing single column\n{people["birthyear"]}")
print(f"Accessing multiple columns\n{people[["birthyear","children"]]}")

# pass list of columns and index
data_f = pd.DataFrame(
    people_dict,
    columns=["birthyear", "weight", "height"],
    index=["Bob", "Alice", "eugene"],
)
print(f"data_f\n{data_f}")
