import numpy as np
import numpy.linalg as linalg

# Rectangular matrix: shape(3, 2)
x = np.array([[1.0, 2.0], [2.0, 3.0], [1.5, 1.0]])

x_pinv = linalg.pinv(x)
print("x_pinv shape:\n", x_pinv.shape)
print("x_pinv:\n", x_pinv)

# Verficitation x and its pesudo inverse x produces Identity Matrix
print("\nx @ x_pinv:\n", np.round(x_pinv @ x))

# another example with m sample and n features along with weights
samples_feat = np.array([[1.0, 2.0], [2.0, 3.0], [1.5, 1.0]])
y = np.array([140.0, 260.0, 170.0])

# Analytical weight calculation via pseudo-inverse:
w = np.linalg.pinv(samples_feat) @ y
print("Optimal weights w:", w)
