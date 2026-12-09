import numpy as np

# dstack
channel_R = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])
channel_G = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

image_rg = np.dstack((channel_R, channel_G))
print("dstack Tensor \n", image_rg)
print("np.dstack shape:", image_rg.shape)
print("\nPixel at (0, 0) across both channels [R, G]:", image_rg[0, 0, :])
