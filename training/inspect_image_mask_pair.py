"""
=====================================================
AEROGUARD V2

PHASE 3.2

VISUAL IMAGE-MASK INSPECTION

Purpose:
---------
Display:

1. RGB Satellite Image
2. Burned Area Mask

Side by side

This helps us verify that the labels are correct.
=====================================================
"""

# ----------------------------------------------------
# IMPORTS
# ----------------------------------------------------

from pathlib import Path

import matplotlib.pyplot as plt
from PIL import Image

# ----------------------------------------------------
# DATASET PATHS
# ----------------------------------------------------

IMAGES_DIR = Path(
    r"dataset\processed_datasets\burned_area_rgb\images"
)

MASKS_DIR = Path(
    r"dataset\processed_datasets\burned_area_rgb\masks"
)

# ----------------------------------------------------
# PICK ONE SAMPLE
# ----------------------------------------------------

image_file = sorted(IMAGES_DIR.glob("*.png"))[0]

# ----------------------------------------------------
# NORMALIZE NAME
#
# Example:
#
# image:
# a1__01_01
#
# mask:
# a1_01_01
# ----------------------------------------------------

# Try exact same filename first
mask_file = MASKS_DIR / image_file.name

# If not found, try single underscore version
if not mask_file.exists():

    mask_name = image_file.stem.replace("__", "_")

    mask_file = MASKS_DIR / f"{mask_name}.png"

print("Image:", image_file.name)
print("Mask :", mask_file.name)

# ----------------------------------------------------
# LOAD IMAGE
# ----------------------------------------------------

image = Image.open(image_file)

# ----------------------------------------------------
# LOAD MASK
# ----------------------------------------------------

mask = Image.open(mask_file)

# ----------------------------------------------------
# DISPLAY
# ----------------------------------------------------

fig, axes = plt.subplots(
    1,
    2,
    figsize=(12, 6)
)

axes[0].imshow(image)
axes[0].set_title("Satellite Image")

axes[1].imshow(mask, cmap="gray")
axes[1].set_title("Burned Area Mask")

plt.tight_layout()

plt.show()