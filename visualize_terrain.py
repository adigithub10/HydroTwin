import numpy as np
import matplotlib.pyplot as plt

# Create a simulated LiDAR-based Digital Elevation Model (DEM)
np.random.seed(42)
dem = np.random.rand(100, 100) * 50  # elevation in meters

# Save DEM so other files can use it
np.save("data/dem_sample.npy", dem)

# Visualize terrain
plt.imshow(dem, cmap="terrain")
plt.colorbar(label="Elevation (meters)")
plt.title("LiDAR-Derived Digital Elevation Model")
plt.xlabel("X coordinate")
plt.ylabel("Y coordinate")
plt.show()
