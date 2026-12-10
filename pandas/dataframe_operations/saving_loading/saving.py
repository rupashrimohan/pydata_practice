import pandas as pd
import numpy as np
from pathlib import Path

my_df = pd.DataFrame(
    [["Biking", 68.5, 1985, np.nan], ["Swimming", 83.1, 1984, 3]],
    columns=["hobby", "weight", "birthyear", "children"],
    index=["alice", "charlie"],
)

print("\nDataframe\n", my_df)
my_df.to_csv("pandas/my_df.csv")
my_df.to_html("pandas/my_df.html")
my_df.to_json("pandas/my_df.json")


for filename in ("pandas/my_df.csv", "pandas/my_df.html", "pandas/my_df.json"):
    print("#", filename)
    print(Path(filename).read_text())
    print()
