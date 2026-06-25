"""
=========================================================
AeroGuard v2
Burned Area Segmentation Dataset Loader
=========================================================

Purpose:
--------
This file loads image-mask pairs for training.

Example:

Image:
a1__01_01.png

Mask:
a1__01_01.png

Output:
(image_tensor, mask_tensor)

This is the first step of the U-Net training pipeline.
=========================================================
"""

# -------------------------------------------------------
# Import required libraries
# -------------------------------------------------------

from pathlib import Path

import torch

from torch.utils.data import Dataset

from PIL import Image

from torchvision import transforms


# =======================================================
# Custom Dataset Class
# =======================================================

class BurnedAreaDataset(Dataset):

    """
    PyTorch Dataset Class

    Responsibilities:
    -----------------
    1. Find all images
    2. Find matching masks
    3. Load image and mask
    4. Convert them into tensors
    5. Return image-mask pair
    """

    def __init__(self, image_dir, mask_dir):

        """
        Runs once when dataset is created.
        """

        # Convert folder paths into Path objects
        self.image_dir = Path(image_dir)
        self.mask_dir = Path(mask_dir)

        # Collect all PNG image files
        self.images = sorted(
            list(self.image_dir.glob("*.png"))
        )

        # Convert image into tensor
        self.image_transform = transforms.ToTensor()

    # ---------------------------------------------------

    def __len__(self):

        """
        Returns dataset size

        Example:
        361 training images
        """

        return len(self.images)

    # ---------------------------------------------------

    def __getitem__(self, index):

        """
        Loads one image-mask pair.
        """

        # Get image path
        image_path = self.images[index]

        # Build matching mask path
        mask_path = (
            self.mask_dir /
            image_path.name
        )

        # Load image
        image = Image.open(image_path).convert("RGB")

        # Load mask
        mask = Image.open(mask_path).convert("L")

        # Convert image to tensor
        image = self.image_transform(image)

        # Convert mask to tensor
        mask = transforms.ToTensor()(mask)

        # Binary mask conversion
        mask = (mask > 0).float()

        return image, mask