import pandas as pd

# Re-ordered Indexes
s1 = pd.Series([10, 20], index=["sample_1", "sample_2"])
s2 = pd.Series([5, 15], index=["sample_2", "sample_1"])
print("Re-ordered Indexes")
print(s1 + s2)

# Mismatched indexes results as NaN
s3 = pd.Series([5, 2, 1], index=["a", "b", "c"])
s4 = pd.Series([9, 0, 1], index=["b", "c", "d"])
print("Mismatched indexes results as NaN")
print(s3 + s4)

# Dictionary Initialization. --- Index label == key label
data = {"a": 100, "b": 300, "c": 400}
weights = pd.Series(data, index=["b", "c", "d"])
print("Dictionary Initialization")
print(weights)

# Fill missing values during assignement
s_1 = pd.Series([10, 20], index=["a", "b"])
s_2 = pd.Series([8, 7], index=["b", "c"])
result = s_1.add(s_2, fill_value=0)
print("Fill Missing Values")
print(result)
