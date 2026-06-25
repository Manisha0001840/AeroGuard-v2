"""
=================================================
AEROGUARD V2
Burned Area Dataset Splitter
=================================================

Purpose:
--------
Split RGB images and masks into:

1. Train
2. Validation
3. Test

Split Ratio:
------------
70% Train
20% Validation
10% Test

Author:
-------
Manisha Kanwar

=================================================
"""

# =================================================
# IMPORTS
# =================================================

import random
import shutil
from pathlib import Path


# =================================================
# SOURCE DATASET
# =================================================

SOURCE_IMAGES = Path(
    "dataset/processed_datasets/burned_area_rgb/images"
)

SOURCE_MASKS = Path(
    "dataset/processed_datasets/burned_area_rgb/masks"
)


# =================================================
# DESTINATION FOLDERS
# =================================================

BASE_OUTPUT = Path(
    "dataset/processed_datasets/burned_area_split"
)


# =================================================
# TRAIN FOLDERS
# =================================================

TRAIN_IMAGES = BASE_OUTPUT / "train" / "images"
TRAIN_MASKS = BASE_OUTPUT / "train" / "masks"


# =================================================
# VALIDATION FOLDERS
# =================================================

VAL_IMAGES = BASE_OUTPUT / "val" / "images"
VAL_MASKS = BASE_OUTPUT / "val" / "masks"


# =================================================
# TEST FOLDERS
# =================================================

TEST_IMAGES = BASE_OUTPUT / "test" / "images"
TEST_MASKS = BASE_OUTPUT / "test" / "masks"


# =================================================
# GET IMAGE FILES
# =================================================

image_files = sorted(
    list(SOURCE_IMAGES.glob("*.png"))
)

print("\nTotal Images Found:", len(image_files))


# =================================================
# RANDOM SHUFFLE
# =================================================

random.seed(42)

random.shuffle(image_files)


# =================================================
# CALCULATE SPLITS
# =================================================

total = len(image_files)

train_count = int(total * 0.70)

val_count = int(total * 0.20)

test_count = total - train_count - val_count


print("\nSplit Information")

print("Train:", train_count)

print("Validation:", val_count)

print("Test:", test_count)


# =================================================
# SPLIT LISTS
# =================================================

train_files = image_files[:train_count]

val_files = image_files[
    train_count:
    train_count + val_count
]

test_files = image_files[
    train_count + val_count:
]


# =================================================
# COPY FUNCTION
# =================================================

def copy_dataset(files, image_dst, mask_dst):

    """
    Copy image-mask pair
    to destination folder.
    """

    copied = 0

    for image_file in files:

        image_name = image_file.name

        mask_file = SOURCE_MASKS / image_name

        if not mask_file.exists():

            print(
                f"Missing Mask: {image_name}"
            )

            continue

        shutil.copy2(
            image_file,
            image_dst / image_name
        )

        shutil.copy2(
            mask_file,
            mask_dst / image_name
        )

        copied += 1

    return copied


# =================================================
# COPY TRAIN
# =================================================

train_total = copy_dataset(
    train_files,
    TRAIN_IMAGES,
    TRAIN_MASKS
)

print(
    f"\nTrain Copied: {train_total}"
)


# =================================================
# COPY VAL
# =================================================

val_total = copy_dataset(
    val_files,
    VAL_IMAGES,
    VAL_MASKS
)

print(
    f"Validation Copied: {val_total}"
)


# =================================================
# COPY TEST
# =================================================

test_total = copy_dataset(
    test_files,
    TEST_IMAGES,
    TEST_MASKS
)

print(
    f"Test Copied: {test_total}"
)


# =================================================
# DONE
# =================================================

print("\nDataset Split Complete")
