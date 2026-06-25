"""
AEROGUARD V2

Find filename mismatches
"""

from pathlib import Path

IMAGES_DIR = Path(
    r"dataset\processed_datasets\burned_area_rgb\images"
)

MASKS_DIR = Path(
    r"dataset\processed_datasets\burned_area_rgb\masks"
)

image_names = {f.stem for f in IMAGES_DIR.glob("*.png")}
mask_names = {f.stem for f in MASKS_DIR.glob("*.png")}

missing_masks = sorted(image_names - mask_names)

print("\nFirst 50 unmatched image names:\n")

for name in missing_masks[:50]:
    print(name)