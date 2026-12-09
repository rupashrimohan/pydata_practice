import numpy as np

matrix = np.array([[10.2, 20.4, 30.1], [40.8, 50.0, 60.5]])

# Save as CSV
np.savetxt(
    "data.csv", matrix, delimiter=",", fmt="%.2f", header="c1,c2,c3", comments=""
)
loaded_csv = np.loadtxt("data.csv", delimiter=",", skiprows=1)
print(loaded_csv)
