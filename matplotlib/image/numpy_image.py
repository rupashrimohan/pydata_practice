import numpy as np
import matplotlib.pyplot as plt

matrix = np.arange(16).reshape(4, 4)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 4))

im1 = ax1.imshow(matrix, cmap="viridis")
ax1.set_title("Default")
fig.colorbar(im1, ax=ax1)

im2 = ax2.imshow(matrix, cmap="hot", interpolation="bicubic")
ax2.set_title('cmap="hot", bicubic')
fig.colorbar(im2, ax=ax2)

plt.tight_layout()
plt.show()
