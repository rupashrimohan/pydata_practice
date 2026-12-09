import pandas as pd

s = pd.Series([10, 50, 30], index=["Alice", "Bob", "Charlie"])
print(s)

# Non-Unique labels
s_non = pd.Series([20, 40, 60], index=["a", "a", "n"])
print(s_non.loc["a"])

# Automatic data alignment
s1 = pd.Series([1, 2], index=["a", "b"])
s2 = pd.Series([10, 20], index=["b", "a"])
print(s1 + s2)

# Label-based Selection
# Single
print(s.loc["Alice"])
# Multiple
print(s.loc[["Alice", "Bob"]])  # includes both labels and its values.
# Index based
print(s.iloc[0:1])  # off-by one
