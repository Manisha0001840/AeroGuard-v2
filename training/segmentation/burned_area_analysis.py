"""
=========================================================
AeroGuard v2

Burned Area Analysis

Outputs:
---------
1. Burned Pixels
2. Burned Area %
3. Severity
4. Bounding Box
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
# SELECT TEST IMAGE
# =====================================================

image_name = sorted(
    os.listdir(TEST_IMAGE_DIR)
)[0]

image_path = os.path.join(
    TEST_IMAGE_DIR,
    image_name
)

print()
print("Analyzing:", image_name)


# =====================================================
# LOAD IMAGE
# =====================================================

image = Image.open(
    image_path
).convert("RGB")

transform = transforms.ToTensor()

image_tensor = transform(
    image
)

image_tensor = image_tensor.unsqueeze(0)

image_tensor = image_tensor.to(device)


# =====================================================
# PREDICT MASK
# =====================================================

with torch.no_grad():

    output = model(image_tensor)

    prediction = torch.sigmoid(output)

prediction = (
    prediction
    .squeeze()
    .cpu()
    .numpy()
)

prediction = (
    prediction > THRESHOLD
).astype(np.uint8)


# =====================================================
# AREA CALCULATION
# =====================================================

burned_pixels = np.sum(prediction)

total_pixels = prediction.shape[0] * prediction.shape[1]

burned_percent = (
    burned_pixels / total_pixels
) * 100


# =====================================================
# SEVERITY
# =====================================================

if burned_percent < 5:

    severity = "LOW"

elif burned_percent < 20:

    severity = "MODERATE"

elif burned_percent < 40:

    severity = "HIGH"

else:

    severity = "CRITICAL"


# =====================================================
# BOUNDING BOX
# =====================================================

rows, cols = np.where(prediction == 1)

if len(rows) > 0:

    ymin = rows.min()
    ymax = rows.max()

    xmin = cols.min()
    xmax = cols.max()

else:

    xmin = ymin = xmax = ymax = None


# =====================================================
# RESULTS
# =====================================================

print()
print("=" * 50)

print("Burned Pixels :", burned_pixels)

print("Total Pixels  :", total_pixels)

print(
    f"Burned Area % : {burned_percent:.2f}"
)

print("Severity      :", severity)

print()

print("Bounding Box")

print("X Min :", xmin)
print("Y Min :", ymin)

print("X Max :", xmax)
print("Y Max :", ymax)

print("=" * 50)