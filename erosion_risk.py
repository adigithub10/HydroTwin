import numpy as np
import matplotlib.pyplot as plt

# Load DEM
dem = np.load("data/dem_sample.npy")

# Calculate terrain slope (gradient)
gx, gy = np.gradient(dem)
slope = np.sqrt(gx**2 + gy**2)

# Identify high erosion risk zones (top 15% slopes)
threshold = np.percentile(slope, 85)
erosion_risk = slope > threshold

plt.imshow(erosion_risk, cmap="Reds")
plt.title("Potential Riverbank Erosion Risk Zones")
plt.colorbar(label="High Risk (True / False)")
plt.xlabel("X coordinate")
plt.ylabel("Y coordinate")
plt.show()
