import numpy as np

# Feature matrix of shape (3,2) -> 3 sample with 2 feature
# f1 = sq.ft of the house
# f2 = no.of.bedrooms
feat_matrix = np.array([[1.2, 2], [2.0, 3], [1.5, 1]])

# Weights of shape(2,1) or (2,)
weights = np.array([100, 20])

# Vectorized prediction of all 3 houses at once.
prediction_prices = feat_matrix @ weights

print("Predicted prices (in $1,000s):")
print(prediction_prices)
