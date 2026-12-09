import numpy as np
import pandas as pd

df = pd.DataFrame({"Price": [10, 20, 30], "Quantity": [3, 4, 2], "Discount": [1, 2, 0]})

df.eval("Total = Price*Quantity-Discount", inplace=True)

print("Evaluating an expression and assign it to total\n", df)
