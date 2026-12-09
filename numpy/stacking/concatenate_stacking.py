import numpy as np

# Concatenate
channel_R = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])
channel_G = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

image_v_rg = np.concatenate((channel_R, channel_G), axis=0)
print("Concatenate along Axis 0 (vertical) \n", image_v_rg)
print("Vertical (Axis 0) shape:", image_v_rg.shape)

image_h_rg = np.concatenate((channel_R, channel_G), axis=1)
print("Concatenate along Axis 1 (Horizontal) \n", image_h_rg)
print("Horizontal (Axis 1) shape:", image_h_rg.shape)

image_d_rg = np.dstack((channel_R, channel_G))
print("dstack \n", image_d_rg)
print("dstack shape:", image_d_rg.shape)

image_stack_rg = np.stack((channel_R, channel_G))
print("Stack \n", image_stack_rg)
print("stack shape:", image_stack_rg.shape)
