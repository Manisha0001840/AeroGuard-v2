"""
=========================================================
AeroGuard v2

Overlay Prediction Visualization

Creates:

1. Original Image
2. Predicted Burned Area
3. Bounding Box
4. Burned Area %

Saves Result Image
=========================================================
"""

import os

import cv2
import torch
import numpy as np

from PIL import Image

from model import UNet


# =====================================================
# SETTINGS
# =====================================================

MODEL_PATH = "models/burned_area_unet.pth"

IMAGE_PATH = (
    "../../dataset/processed_datasets/"
    "burned_area_split/test/images/"
    "a1__01_10.png"
)

SAVE_PATH = "results/a1__01_10_result.png"


# =====================================================
# LOAD MODEL
# =====================================================

device = torch.device("cpu")

model = UNet()

model.load_state_dict(
    torch.load(
        MODEL_PATH,
        map_location=device
    )
)

model.eval()

print("Model Loaded Successfully")


# =====================================================
# LOAD IMAGE
# =====================================================

image = Image.open(IMAGE_PATH).convert("RGB")

original = np.array(image)

image = image.resize((256, 256))

image_np = np.array(image)

image_tensor = (
    torch.tensor(image_np)
    .permute(2, 0, 1)
    .float()
    / 255.0
)

image_tensor = image_tensor.unsqueeze(0)


# =====================================================
# PREDICT
# =====================================================

with torch.no_grad():

    prediction = model(image_tensor)

    prediction = torch.sigmoid(prediction)

    prediction = prediction.squeeze().numpy()

mask = (prediction > 0.5).astype(np.uint8)


# =====================================================
# BURNED AREA %
# =====================================================

burned_pixels = np.sum(mask)

total_pixels = mask.size

burned_percent = (
    burned_pixels /
    total_pixels
) * 100


# =====================================================
# BOUNDING BOX
# =====================================================

coords = np.column_stack(
    np.where(mask > 0)
)

overlay = original.copy()

if len(coords) > 0:

    y_min, x_min = coords.min(axis=0)

    y_max, x_max = coords.max(axis=0)

    h_original, w_original = overlay.shape[:2]

    scale_x = w_original / 256
    scale_y = h_original / 256

    x_min = int(x_min * scale_x)
    x_max = int(x_max * scale_x)

    y_min = int(y_min * scale_y)
    y_max = int(y_max * scale_y)

    cv2.rectangle(
        overlay,
        (x_min, y_min),
        (x_max, y_max),
        (255, 0, 0),
        3
    )

    cv2.putText(
        overlay,
        f"Burned: {burned_percent:.2f}%",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 0, 0),
        2
    )


# =====================================================
# SAVE RESULT
# =====================================================

overlay_bgr = cv2.cvtColor(
    overlay,
    cv2.COLOR_RGB2BGR
)

cv2.imwrite(
    SAVE_PATH,
    overlay_bgr
)

print()
print("=" * 50)
print("Result Saved")
print(SAVE_PATH)
print("=" * 50)