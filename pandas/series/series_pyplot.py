import matplotlib.pyplot as plt
import pandas as pd

temperatures = [4.4, 5.1, 6.1, 6.2, 6.1, 6.1, 5.7, 5.2, 4.7, 4.1, 3.9, 3.5]
s = pd.Series(temperatures, name="Temperatures")
s.plot()
plt.show()
