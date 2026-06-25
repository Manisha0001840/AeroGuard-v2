from pathlib import Path

# ============================================================
# AeroGuard
# Fix remaining K and M1 mask filenames
# ============================================================

MASK_DIR = Path(
    "dataset/processed_datasets/burned_area_rgb/masks"
)

renamed = 0

for mask_file in MASK_DIR.glob("*.png"):

    name = mask_file.stem

    new_name = name

    # --------------------------------------------------------
    # k_1_1  -> k__1_1
    # --------------------------------------------------------

    if name.startswith("k_"):
        new_name = name.replace("k_", "k__", 1)

    # --------------------------------------------------------
    # m1_1_1 -> m1__1_1
    # --------------------------------------------------------

    if name.startswith("m1_"):
        new_name = name.replace("m1_", "m1__", 1)

    if new_name != name:

        old_path = mask_file
        new_path = mask_file.with_name(new_name + ".png")

        old_path.rename(new_path)

        renamed += 1

print()
print("=" * 40)
print("FILES RENAMED :", renamed)
print("=" * 40)
print()