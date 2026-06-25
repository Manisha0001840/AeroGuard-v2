"""
=========================================================
AeroGuard v2

Segmentation Evaluation

Metrics:
---------
1. IoU
2. Dice Score
3. Pixel Accuracy

Evaluates entire test dataset.
=========================================================
"""

import os
import torch
import numpy as np

from PIL import Image
from torchvision import transforms

from model import UNet


# =====================================================
# CONFIG
# =====================================================

MODEL_PATH = "models/burned_area_unet.pth"

TEST_IMAGE_DIR = "../../dataset/processed_datasets/burned_area_split/test/images"
TEST_MASK_DIR = "../../dataset/processed_datasets/burned_area_split/test/masks"

THRESHOLD = 0.5


# =====================================================
# DEVICE
# =====================================================

device = torch.device("cpu")


# =====================================================
# LOAD MODEL
# =====================================================

model = UNet()

model.load_state_dict(
    torch.load(
        MODEL_PATH,
        map_location=device
    )
)

model.to(device)

model.eval()

print("Model Loaded Successfully")


# =====================================================
# METRIC FUNCTIONS
# =====================================================

def calculate_iou(pred, target):

    intersection = np.logical_and(
        pred,
        target
    ).sum()

    union = np.logical_or(
        pred,
        target
    ).sum()

    if union == 0:
        return 1.0

    return intersection / union


def calculate_dice(pred, target):

    intersection = np.logical_and(
        pred,
        target
    ).sum()

    total = pred.sum() + target.sum()

    if total == 0:
        return 1.0

    return (
        2 * intersection
    ) / total


def calculate_accuracy(pred, target):

    correct = (
        pred == target
    ).sum()

    total = target.size

    return correct / total


# =====================================================
# EVALUATION
# =====================================================

transform = transforms.ToTensor()

image_files = sorted(
    os.listdir(TEST_IMAGE_DIR)
)

ious = []
dices = []
accuracies = []

print()
print("Evaluating Test Dataset...")
print()

for image_name in image_files:

    image_path = os.path.join(
        TEST_IMAGE_DIR,
        image_name
    )

    mask_path = os.path.join(
        TEST_MASK_DIR,
        image_name
    )

    # -----------------------------------------
    # Load Image
    # -----------------------------------------

    image = Image.open(
        image_path
    ).convert("RGB")

    image_tensor = transform(
        image
    ).unsqueeze(0)

    image_tensor = image_tensor.to(
        device
    )

    # -----------------------------------------
    # Load Mask
    # -----------------------------------------

    gt_mask = Image.open(
        mask_path
    ).convert("L")

    gt_mask = np.array(gt_mask)

    gt_mask = (
        gt_mask > 0
    ).astype(np.uint8)

    # -----------------------------------------
    # Prediction
    # -----------------------------------------

    with torch.no_grad():

        output = model(
            image_tensor
        )

        prediction = torch.sigmoid(
            output
        )

    prediction = (
        prediction
        .squeeze()
        .cpu()
        .numpy()
    )

    prediction = (
        prediction > THRESHOLD
    ).astype(np.uint8)

    # -----------------------------------------
    # Metrics
    # -----------------------------------------

    iou = calculate_iou(
        prediction,
        gt_mask
    )

    dice = calculate_dice(
        prediction,
        gt_mask
    )

    acc = calculate_accuracy(
        prediction,
        gt_mask
    )

    ious.append(iou)
    dices.append(dice)
    accuracies.append(acc)


# =====================================================
# FINAL RESULTS
# =====================================================

print("=" * 50)

print(
    f"Average IoU      : {np.mean(ious):.4f}"
)

print(
    f"Average Dice     : {np.mean(dices):.4f}"
)

print(
    f"Pixel Accuracy   : {np.mean(accuracies):.4f}"
)

print("=" * 50)