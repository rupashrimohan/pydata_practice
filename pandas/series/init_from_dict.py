import pandas as pd

weights = {"a": 100, "b": 200, "c": 300}
s3 = pd.Series(weights)
print("s3\n", s3)

# with index labels
s4 = pd.Series(weights, index=["b", "l", "a"])
print("Match Index label with keys")
print("s4\n", s4)

# setting dtype and name
data = {"x": 9, "y": 4, "v": 34}

s = pd.Series(data, dtype="float32", name="measurements")
print("Set dtype and name")
print(s)
