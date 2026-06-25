"""
=========================================================
AEROGUARD V2
PHASE 2.5

Convert ONE TIFF Image into RGB PNG

Purpose:
--------
Our satellite dataset contains 12-band TIFF images.

YOLO cannot directly use these files.

This script:

1. Reads a TIFF image
2. Extracts RGB bands
3. Normalizes pixel values
4. Saves a PNG image

Author:
Manisha Kanwar
=========================================================
"""

# -------------------------------------------------------
# IMPORTS
# -------------------------------------------------------

import rasterio
import numpy as np
from PIL import Image
from pathlib import Path


# -------------------------------------------------------
# INPUT IMAGE
# -------------------------------------------------------

INPUT_TIFF = Path(
    r"C:\Users\MANISHA KANWAR\OneDrive\Desktop\PROJECTS\AeroGuard_v2\dataset\raw_datasets\burned_area_segmentation\dataset\ChebyKANGAN\data\images\a1__01_01.tif"
)

# -------------------------------------------------------
# OUTPUT IMAGE
# -------------------------------------------------------

OUTPUT_PNG = Path(
    r"C:\Users\MANISHA KANWAR\OneDrive\Desktop\PROJECTS\AeroGuard_v2\dataset\processed_datasets\burned_area_rgb\a1__01_01.png"
)

# -------------------------------------------------------
# READ TIFF
# -------------------------------------------------------

print("\nOpening TIFF image...")

with rasterio.open(INPUT_TIFF) as src:

    print("Reading RGB bands...")

    # Sentinel-2 Natural Color Composite
    # Band 4 -> Red
    # Band 3 -> Green
    # Band 2 -> Blue

    red = src.read(4)
    green = src.read(3)
    blue = src.read(2)

# -------------------------------------------------------
# STACK CHANNELS
# -------------------------------------------------------

print("Creating RGB image...")

rgb = np.dstack((red, green, blue))

# -------------------------------------------------------
# NORMALIZATION
# -------------------------------------------------------

print("Normalizing values...")

rgb_min = rgb.min()
rgb_max = rgb.max()

rgb = (rgb - rgb_min) / (rgb_max - rgb_min)

rgb = (rgb * 255).astype(np.uint8)

# -------------------------------------------------------
# SAVE IMAGE
# -------------------------------------------------------

print("Saving PNG image...")

Image.fromarray(rgb).save(OUTPUT_PNG)

print("\n===================================")
print("RGB Conversion Successful")
print("Saved File:")
print(OUTPUT_PNG)
print("===================================")