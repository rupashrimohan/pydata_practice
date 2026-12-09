import numpy as np
import pandas as pd

grades_array = np.array([[8, 8, 9], [10, 9, 9], [4, 8, 2], [9, 10, 10]])

grades_df = pd.DataFrame(
    grades_array,
    columns=["sep", "oct", "nov"],
    index=["alice", "bob", "charlie", "dobby"],
)
print("\nDataFrame built on top of ndarray\n", grades_df)

bonus_array = np.array([[0, np.nan, 2], [np.nan, 1, 0], [0, 1, 0], [3, 3, 0]])
bonus_points = pd.DataFrame(
    bonus_array,
    columns=["oct", "nov", "dec"],
    index=["bob", "colin", "darwin", "charles"],
)
print("\nDataFrame built on top of ndarray\n", bonus_points)


# Addition
add_df = (grades_df + bonus_points).fillna(0)
print("\nAddition\n", add_df)
