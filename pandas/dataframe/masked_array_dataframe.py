import numpy as np
import pandas as pd

values = [
    [1985, np.nan, "Biking", 68],
    [1984, 3, "Dancing", 83],
    [1992, 0, np.nan, 112],
]
masked_array = np.ma.asarray(values, dtype=object)
masked_array[(0, 2), (1, 2)] = np.ma.masked
data = pd.DataFrame(
    masked_array,
    columns=["birthyear", "children", "hobby", "weight"],
    index=["alice", "bob", "charles"],
)
print("Masked Array")
print(masked_array)

# Also possible to create dataframe with Dictionary of dictionaries
