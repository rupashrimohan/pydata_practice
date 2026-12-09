import pandas as pd
import numpy as np

# creating series
# From List
s = pd.Series([10, 20, 30], index=["a", "b", "c"], name="scores")
print(s)

# From Dictionary
s_dict = pd.Series({"banana": 3, "apple": 6, "mango": 2})
print(s_dict)

# From linspace
s_line = pd.Series(np.linspace(0, 6, 4))
print(s_line)
