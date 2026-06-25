"""
=========================================================
AEROGUARD V2

PHASE 2.6
FULL DATASET CONVERSION

Purpose:
--------
Convert ALL TIFF images and masks into PNG format.

Input:

ChebyKANGAN/
    data/
        images/*.tif
        labels/*.tif

Output:

processed_datasets/
    burned_area_rgb/
        images/*.png
        masks/*.png

Why?

PNG files are:

- Easier to inspect
- Easier to visualize
- Easier to debug
- Useful for segmentation workflows

=========================================================
"""

# -------------------------------------------------------
# IMPORTS
# -------------------------------------------------------

from pathlib import Path

import numpy as np
import rasterio
from PIL import Image

# -------------------------------------------------------
# INPUT FOLDERS
# -------------------------------------------------------

INPUT_IMAGES = Path(
    r"C:\Users\MANISHA KANWAR\OneDrive\Desktop\PROJECTS\AeroGuard_v2\dataset\raw_datasets\burned_area_segmentation\dataset\ChebyKANGAN\data\images"
)

INPUT_MASKS = Path(
    r"C:\Users\MANISHA KANWAR\OneDrive\Desktop\PROJECTS\AeroGuard_v2\dataset\raw_datasets\burned_area_segmentation\dataset\ChebyKANGAN\data\labels"
)

# -------------------------------------------------------
# OUTPUT FOLDERS
# -------------------------------------------------------

OUTPUT_IMAGES = Path(
    r"C:\Users\MANISHA KANWAR\OneDrive\Desktop\PROJECTS\AeroGuard_v2\dataset\processed_datasets\burned_area_rgb\images"
)

OUTPUT_MASKS = Path(
    r"C:\Users\MANISHA KANWAR\OneDrive\Desktop\PROJECTS\AeroGuard_v2\dataset\processed_datasets\burned_area_rgb\masks"
)

# -------------------------------------------------------
# CREATE OUTPUT FOLDERS IF NEEDED
# -------------------------------------------------------

OUTPUT_IMAGES.mkdir(parents=True, exist_ok=True)
OUTPUT_MASKS.mkdir(parents=True, exist_ok=True)

# -------------------------------------------------------
# FIND ALL TIFF FILES
# -------------------------------------------------------

image_files = sorted(INPUT_IMAGES.glob("*.tif"))
mask_files = sorted(INPUT_MASKS.glob("*.tif"))

print("\n======================================")
print("AEROGUARD DATASET CONVERSION")
print("======================================")

print(f"\nImages Found : {len(image_files)}")
print(f"Masks Found  : {len(mask_files)}")

# -------------------------------------------------------
# CONVERT IMAGES
# -------------------------------------------------------

print("\nConverting Images...")

for index, image_path in enumerate(image_files, start=1):

    with rasterio.open(image_path) as src:

        # Sentinel Natural Color Composite
        red = src.read(4)
        green = src.read(3)
        blue = src.read(2)

        rgb = np.dstack((red, green, blue))

        # Normalize values to 0-255

        rgb_min = rgb.min()
        rgb_max = rgb.max()

        rgb = (rgb - rgb_min) / (rgb_max - rgb_min)

        rgb = (rgb * 255).astype(np.uint8)

        output_file = OUTPUT_IMAGES / (
            image_path.stem + ".png"
        )

        Image.fromarray(rgb).save(output_file)

    # Progress message every 50 files

    if index % 50 == 0:
        print(f"Converted {index} images")

# -------------------------------------------------------
# CONVERT MASKS
# -------------------------------------------------------

print("\nConverting Masks...")

for index, mask_path in enumerate(mask_files, start=1):

    with rasterio.open(mask_path) as src:

        mask = src.read(1)

        mask_min = mask.min()
        mask_max = mask.max()

        if mask_max > mask_min:

            mask = (
                (mask - mask_min)
                / (mask_max - mask_min)
                * 255
            )

        mask = mask.astype(np.uint8)

        output_file = OUTPUT_MASKS / (
            mask_path.stem + ".png"
        )

        Image.fromarray(mask).save(output_file)

    if index % 50 == 0:
        print(f"Converted {index} masks")

# -------------------------------------------------------
# FINISHED
# -------------------------------------------------------

print("\n======================================")
print("DATASET CONVERSION COMPLETED")
print("======================================")

print(f"\nPNG Images Folder:")
print(OUTPUT_IMAGES)

print(f"\nPNG Masks Folder:")
print(OUTPUT_MASKS)
