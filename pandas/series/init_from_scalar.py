import pandas as pd

s = pd.Series(5, index=["a", "b", "c"])
print("Init from Scalar")
print(s)

# Range
s_rge = pd.Series(0.0, index=range(4))
print("Range of Scalar values")
print(s_rge)

# String
s_string = pd.Series("pending", index=["task_1", "task_2", "task_3"], name="statuses")
print(s_string)

# without index
s_noidx = pd.Series(5)
print(s_noidx)
