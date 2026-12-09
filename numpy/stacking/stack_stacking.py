import numpy as np

channel_R = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])
channel_G = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

# Default axis 0
image_stk_def_rg = np.stack((channel_R, channel_G))
print("Stack (Default) \n", image_stk_def_rg)
print("stack shape:", image_stk_def_rg.shape)

# axis 1
image_stk_ax1_rg = np.stack((channel_R, channel_G), axis=1)
print("Stack (Axis 1)\n", image_stk_ax1_rg)
print("stack shape:", image_stk_ax1_rg.shape)

# axis 2
image_stk_ax2_rg = np.stack((channel_R, channel_G), axis=2)
print("Stack (Axis 2) \n", image_stk_ax2_rg)
print("stack shape:", image_stk_ax2_rg.shape)
