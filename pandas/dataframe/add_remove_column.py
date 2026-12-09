import pandas as pd
import numpy as np

people = pd.DataFrame(
    {
        "birthyear": {"alice": 1985, "bob": 1984, "charles": 1992},
        "hobby": {"alice": "Biking", "bob": "Dancing"},
        "weight": {"alice": 68, "bob": 83, "charles": 112},
        "children": {"bob": 3, "charles": 0},
    }
)
print(people)

# Column into Row
stacked = people.stack()
print("\nStacked\n", stacked)

# Row into Column
unstacked = people.unstack()
print("\nUnStacked\n", unstacked)


# Example No.2
score_brd = pd.DataFrame({"Name": ["Alice", "Bob", "Charlie"], "Score": [85, 92, 89]})
print("\nScoreBoard\n", score_brd)

# Add column at the end of the dataframe (match the count)
score_brd["Age"] = [56, 43, 32]
print("\nScoreBoard after adding age\n", score_brd)

# Add derived column using existing column
score_brd["Passed"] = score_brd["Score"] > 85

# Add column with single scalar value
score_brd["Course"] = "ML"
print("\nScoreBoard after adding Devired Column and Single scalar value\n", score_brd)

# Insert
score_brd.insert(0, "ID", [101, 102, 103])
print("\nScoreBoard after insert column at 0\n", score_brd)
