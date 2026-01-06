import numpy as np
import matplotlib.pyplot as plt

# Load the DEM created from LiDAR
dem = np.load("data/dem_sample.npy")

# Set flood water level (meters)
flood_level = 20

# Identify flooded areas
flooded_area = dem < flood_level

plt.imshow(flooded_area, cmap="Blues")
plt.title(f"Flood Simulation (Water Level = {flood_level} m)")
plt.colorbar(label="Flooded Area (1 = Flooded)")
plt.xlabel("X coordinate")
plt.ylabel("Y coordinate")
plt.show()
