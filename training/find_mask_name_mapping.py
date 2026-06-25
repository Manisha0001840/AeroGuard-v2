"""
AEROGUARD

Find image-mask naming differences
"""

from pathlib import Path

IMAGES = Path(
    "dataset/processed_datasets/burned_area_rgb/images"
)

MASKS = Path(
    "dataset/processed_datasets/burned_area_rgb/masks"
)

image_names = {
    x.stem for x in IMAGES.glob("*.png")
}

mask_names = {
    x.stem for x in MASKS.glob("*.png")
}

print("\nUNMATCHED IMAGE NAMES\n")

count = 0

for name in sorted(image_names):

    if name not in mask_names:

        print(name)

        count += 1

    if count >= 100:
        break