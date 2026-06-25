"""
=========================================================
AEROGUARD V2
PHASE 2 : BURNED AREA DATASET INSPECTION
=========================================================

Purpose:
--------
This script inspects one TIFF image from the
Burned Area Segmentation Dataset.

We want to know:

1. Number of spectral bands
2. Image dimensions
3. Data type
4. Metadata

Why?

YOLO normally works with:

    JPG
    PNG

But our dataset contains:

    TIFF

with multiple spectral bands.

Before training we must understand
what is inside these files.
"""

# -------------------------------------------------------
# IMPORTS
# -------------------------------------------------------

# Rasterio is used for satellite images
# and geospatial raster files.
import rasterio

# Pathlib makes file handling easier.
# -------------------------------------------------------
# AUTOMATIC TIFF DISCOVERY
# -------------------------------------------------------

from pathlib import Path

DATASET_ROOT = Path(
    r"C:\Users\MANISHA KANWAR\OneDrive\Desktop\PROJECTS\AeroGuard_v2\dataset\raw_datasets\burned_area_segmentation"
)

all_tifs = list(DATASET_ROOT.rglob("*.tif"))

print(f"\nFound {len(all_tifs)} TIFF files")

IMAGE_PATH = all_tifs[0]

print(f"\nUsing file:\n{IMAGE_PATH}\n")


# -------------------------------------------------------
# OPEN TIFF FILE
# -------------------------------------------------------

with rasterio.open(IMAGE_PATH) as src:

    print("\n")
    print("=" * 60)
    print("AEROGUARD TIFF INSPECTION")
    print("=" * 60)

    # ---------------------------------------------------
    # BASIC INFORMATION
    # ---------------------------------------------------

    print("\nBasic Information")
    print("-" * 40)

    print("File Name :", IMAGE_PATH.name)

    # Number of spectral bands
    print("Band Count :", src.count)

    # Width in pixels
    print("Width :", src.width)

    # Height in pixels
    print("Height :", src.height)

    # Data type
    print("Data Type :", src.dtypes)

    # Coordinate system
    print("Coordinate Reference System :")
    print(src.crs)

    # ---------------------------------------------------
    # BAND INFORMATION
    # ---------------------------------------------------

    print("\nBand Information")
    print("-" * 40)

    for band in range(1, src.count + 1):

        band_data = src.read(band)

        print(
            f"Band {band}: "
            f"Min={band_data.min()} "
            f"Max={band_data.max()} "
            f"Shape={band_data.shape}"
        )

    # ---------------------------------------------------
    # METADATA
    # ---------------------------------------------------

    print("\nMetadata")
    print("-" * 40)

    print(src.meta)

print("\n")
print("=" * 60)
print("INSPECTION COMPLETED")
print("=" * 60)