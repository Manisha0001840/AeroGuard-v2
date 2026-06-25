"""
=================================================
AEROGUARD V2

PHASE 3.1
DATASET AUDIT

Purpose:
---------
Check:

1. Image count
2. Mask count
3. Matching filenames
4. Missing files
5. Basic dataset health
=================================================
"""

from pathlib import Path

# ------------------------------------------------
# DATASET PATHS
# ------------------------------------------------

IMAGES_DIR = Path(
    r"dataset\processed_datasets\burned_area_rgb\images"
)

MASKS_DIR = Path(
    r"dataset\processed_datasets\burned_area_rgb\masks"
)

# ------------------------------------------------
# LOAD FILES
# ------------------------------------------------

image_files = sorted(IMAGES_DIR.glob("*.png"))
mask_files = sorted(MASKS_DIR.glob("*.png"))

print("\n=================================")
print("AEROGUARD DATASET AUDIT")
print("=================================")

print(f"\nImages Found : {len(image_files)}")
print(f"Masks Found  : {len(mask_files)}")

# ------------------------------------------------
# COMPARE FILENAMES
# ------------------------------------------------

# ------------------------------------------------
# NORMALIZE NAMES
# ------------------------------------------------

def normalize_name(name):
    """
    Convert:

    a1__01_01 -> a1_01_01
    a2__1_1   -> a2_1_1
    b__01_01  -> b_01_01
    """

    return name.replace("__", "_")


image_names = {
    normalize_name(f.stem)
    for f in image_files
}

mask_names = {
    normalize_name(f.stem)
    for f in mask_files
}

missing_masks = image_names - mask_names
missing_images = mask_names - image_names

print("\nChecking Pair Integrity...")

print(f"Missing Masks  : {len(missing_masks)}")
print(f"Missing Images : {len(missing_images)}")

if len(missing_masks) == 0 and len(missing_images) == 0:
    print("\n✓ Dataset Pairing Looks Good")
else:
    print("\n⚠ Pairing Issues Found")

print("\nAudit Complete")