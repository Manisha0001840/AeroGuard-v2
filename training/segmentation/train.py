"""
=========================================================
AeroGuard v2

Burned Area Segmentation Training

Purpose
-------
Train U-Net to detect burned areas from
satellite imagery.

Dataset
-------
burned_area_split

Output
------
models/burned_area_unet.pth

=========================================================
"""

# ------------------------------------------------------
# Imports
# ------------------------------------------------------

import os

import torch
import torch.nn as nn

from torch.utils.data import DataLoader

# Import our custom dataset
from dataset import BurnedAreaDataset

# Import U-Net model
from model import UNet


# ======================================================
# DEVICE CONFIGURATION
# ======================================================

# Use GPU if available
# Otherwise use CPU

DEVICE = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)

print()
print("Training Device:", DEVICE)
print()


# ======================================================
# DATASET PATHS
# ======================================================

TRAIN_IMAGE_DIR = (
    "../../dataset/processed_datasets/"
    "burned_area_split/train/images"
)

TRAIN_MASK_DIR = (
    "../../dataset/processed_datasets/"
    "burned_area_split/train/masks"
)

VAL_IMAGE_DIR = (
    "../../dataset/processed_datasets/"
    "burned_area_split/val/images"
)

VAL_MASK_DIR = (
    "../../dataset/processed_datasets/"
    "burned_area_split/val/masks"
)

# ======================================================
# DATASET OBJECTS
# ======================================================

train_dataset = BurnedAreaDataset(
    TRAIN_IMAGE_DIR,
    TRAIN_MASK_DIR
)

val_dataset = BurnedAreaDataset(
    VAL_IMAGE_DIR,
    VAL_MASK_DIR
)

# Debug information
print()
print("Train Dataset Size:", len(train_dataset))
print("Validation Dataset Size:", len(val_dataset))
print()

# ======================================================
# DATALOADERS
# ======================================================

# Batch Size:
# Number of images processed together

BATCH_SIZE = 4

train_loader = DataLoader(
    train_dataset,
    batch_size=BATCH_SIZE,
    shuffle=True
)

val_loader = DataLoader(
    val_dataset,
    batch_size=BATCH_SIZE,
    shuffle=False
)

print("Train Samples:", len(train_dataset))
print("Val Samples  :", len(val_dataset))
print()


# ======================================================
# MODEL
# ======================================================

model = UNet().to(DEVICE)


# ======================================================
# LOSS FUNCTION
# ======================================================

# Binary Segmentation:
#
# 0 = Background
# 1 = Burned Area

criterion = nn.BCEWithLogitsLoss()


# ======================================================
# OPTIMIZER
# ======================================================

optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.001
)


# ======================================================
# TRAINING SETTINGS
# ======================================================
# ======================================================
# TRAINING SETTINGS
# ======================================================

EPOCHS = 30

# Best validation loss tracker
best_val_loss = float("inf")

# ======================================================
# TRAINING LOOP
# ======================================================

for epoch in range(EPOCHS):

    print()
    print("=" * 60)
    print(f"Epoch {epoch + 1}/{EPOCHS}")
    print("=" * 60)

    # --------------------------------------------------
    # TRAINING MODE
    # --------------------------------------------------

    model.train()

    train_loss = 0.0

    batch_idx = 0

    for images, masks in train_loader:

        # Move tensors to CPU/GPU
        images = images.to(DEVICE)
        masks = masks.to(DEVICE)

        # Clear old gradients
        optimizer.zero_grad()

        # Forward pass
        outputs = model(images)

        # Compute loss
        loss = criterion(
            outputs,
            masks
        )

        # Backpropagation
        loss.backward()

        # Update weights
        optimizer.step()

        # Store batch loss
        train_loss += loss.item()

        print(
            f"Batch {batch_idx:03d} | "
            f"Loss = {loss.item():.6f}"
        )

        batch_idx += 1

    # --------------------------------------------------
    # TRAIN LOSS
    # --------------------------------------------------

    avg_train_loss = (
        train_loss / len(train_loader)
    )

    print()
    print(
        f"Average Train Loss: "
        f"{avg_train_loss:.6f}"
    )

    # --------------------------------------------------
    # VALIDATION
    # --------------------------------------------------

    model.eval()

    val_loss = 0.0

    with torch.no_grad():

        for images, masks in val_loader:

            images = images.to(DEVICE)
            masks = masks.to(DEVICE)

            outputs = model(images)

            loss = criterion(
                outputs,
                masks
            )

            val_loss += loss.item()

    avg_val_loss = (
        val_loss / len(val_loader)
    )

    print(
        f"Average Validation Loss: "
        f"{avg_val_loss:.6f}"
    )

    # --------------------------------------------------
    # SAVE BEST MODEL
    # --------------------------------------------------

    if avg_val_loss < best_val_loss:

        best_val_loss = avg_val_loss

        os.makedirs(
            "models",
            exist_ok=True
        )

        torch.save(
            model.state_dict(),
            "models/burned_area_unet.pth"
        )

        print()
        print("✓ Best Model Saved")
        print(
            f"Validation Loss = "
            f"{avg_val_loss:.6f}"
        )

# ======================================================
# TRAINING COMPLETE
# ======================================================

print()
print("=" * 60)
print("TRAINING COMPLETE")
print("=" * 60)

print()
print(
    "Best Validation Loss:",
    best_val_loss
)
print()

print(
    "Model Location:"
)
print(
    "models/burned_area_unet.pth"
)
print()