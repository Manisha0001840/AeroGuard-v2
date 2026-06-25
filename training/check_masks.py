"""
AEROGUARD V2

Check mask statistics
"""

from pathlib import Path
from PIL import Image
import numpy as np

MASK_DIR = Path(
    r"dataset\processed_datasets\burned_area_rgb\masks"
)

mask_files = sorted(MASK_DIR.glob("*.png"))

print("\nChecking first 20 masks...\n")

for mask_file in mask_files[:20]:

    mask = np.array(Image.open(mask_file))

    unique_values = np.unique(mask)

    print(
        mask_file.name,
        " -> ",
        unique_values
    )