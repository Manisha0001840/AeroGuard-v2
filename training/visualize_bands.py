"""
AEROGUARD V2
PHASE 2.4

Visualize Sentinel Bands
"""

import rasterio
import matplotlib.pyplot as plt
from pathlib import Path

IMAGE_PATH = Path(
    r"C:\Users\MANISHA KANWAR\OneDrive\Desktop\PROJECTS\AeroGuard_v2\dataset\raw_datasets\burned_area_segmentation\dataset\ChebyKANGAN\data\images\a1__01_01.tif"
)

with rasterio.open(IMAGE_PATH) as src:

    print("Band Count:", src.count)

    fig, axes = plt.subplots(1, 3, figsize=(15, 5))

    band1 = src.read(1)
    band4 = src.read(4)
    band8 = src.read(8)

    axes[0].imshow(band1, cmap="gray")
    axes[0].set_title("Band 1")

    axes[1].imshow(band4, cmap="gray")
    axes[1].set_title("Band 4")

    axes[2].imshow(band8, cmap="gray")
    axes[2].set_title("Band 8")

    plt.tight_layout()
    plt.show()