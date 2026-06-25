"""
=================================================
AEROGUARD V2

PHASE 3.1.2
MASK NAME REPAIR

Purpose:
---------
Images:
    a1__01_01.png

Masks:
    a1_01_01.png

We rename masks so both match.
=================================================
"""

from pathlib import Path

# ------------------------------------------------
# MASK FOLDER
# ------------------------------------------------

MASK_DIR = Path(
    r"dataset\processed_datasets\burned_area_rgb\masks"
)

# ------------------------------------------------
# FIND ALL MASKS
# ------------------------------------------------

mask_files = sorted(MASK_DIR.glob("*.png"))

print("\n=================================")
print("REPAIRING MASK FILENAMES")
print("=================================")

renamed_count = 0

# ------------------------------------------------
# RENAME
# ------------------------------------------------

for mask_file in mask_files:

    old_name = mask_file.stem

    # Only fix files that start with a1_
    # Example:
    # a1_01_01 -> a1__01_01

    if old_name.startswith("a1_"):

        new_name = old_name.replace("a1_", "a1__", 1)

        new_path = mask_file.with_name(
            new_name + ".png"
        )

        mask_file.rename(new_path)

        renamed_count += 1

print(f"\nRenamed Files : {renamed_count}")
print("\nRepair Complete")
