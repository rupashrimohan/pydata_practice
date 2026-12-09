import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import numpy as np

# matplotlib treats the image as a Numpy array of Pixel values

# matrix = np.arange(16).reshape(4, 4)
img = mpimg.imread("poly_curve.png")
print(img.shape)


# Display
fig, ax = plt.subplots()
ax.imshow(img)
ax.axis("off")
plt.show()
