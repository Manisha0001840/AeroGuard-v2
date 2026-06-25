"""
====================================================
AEROGUARD V2

FINAL MASK NAME REPAIR

Fixes:

a2_1_1      -> a2__1_1
b_01_01     -> b__01_01

sefer__01_01 -> sefer_01_01

====================================================
"""

from pathlib import Path

MASK_DIR = Path(
    "dataset/processed_datasets/burned_area_rgb/masks"
)

renamed = 0

for mask_file in MASK_DIR.glob("*.png"):

    old_name = mask_file.name
    new_name = old_name

    # ------------------------------------------
    # Fix a2 dataset
    # ------------------------------------------

    if old_name.startswith("a2_") and "__" not in old_name:

        new_name = old_name.replace(
            "a2_",
            "a2__",
            1
        )

    # ------------------------------------------
    # Fix b dataset
    # ------------------------------------------

    elif old_name.startswith("b_") and "__" not in old_name:

        new_name = old_name.replace(
            "b_",
            "b__",
            1
        )

    # ------------------------------------------
    # Fix sefer dataset
    # ------------------------------------------

    elif old_name.startswith("sefer__"):

        new_name = old_name.replace(
            "sefer__",
            "sefer_",
            1
        )

    # ------------------------------------------
    # Rename file
    # ------------------------------------------

    if new_name != old_name:

        old_path = MASK_DIR / old_name
        new_path = MASK_DIR / new_name

        old_path.rename(new_path)

        renamed += 1

print("\n=================================")
print("FILES RENAMED :", renamed)
print("=================================")