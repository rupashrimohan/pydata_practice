import pandas as pd

df = pd.DataFrame(
    {
        "Name": ["Alice", "Bob", "Charlie", "David"],
        "Department": ["Engineering", "HR", "Engineering", "Sales"],
        "Size": ["Medium", "Small", "Large", "Small"],
    }
)

print(f"\nDataFrame:\n{df}")

# convert string column to category
df["Department"] = df["Department"].astype("category")

# size
df["Size"] = pd.Categorical(
    df["Size"], categories=["Small", "Medium", "Large"], ordered=True
)

# sort values
print(f"\nSorting the Dataframe as per the size\n{df.sort_values("Size")}")
