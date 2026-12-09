import pandas as pd

df1 = pd.DataFrame({"Name": ["Alice", "Bob"], "Scores": [80, 99]})
df2 = pd.DataFrame({"Name": ["Charles", "Diana"], "Scores": [23, 54]})

# Concat along axis 0
print(f"\nConcat along Axis 0\n{pd.concat([df1,df2],ignore_index=True)}")

# Concat along axis 1
print(f"\nConcat along Axis 1\n{pd.concat([df1,df2],axis=1)}")
