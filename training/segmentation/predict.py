"""
=========================================================
AeroGuard v2

Burned Area Prediction

Purpose:
---------
Load trained U-Net and predict burned area mask.

Display:
---------
1. Original Image
2. Ground Truth Mask
3. Predicted Mask
=========================================================
"""

import os

import torch
import matplotlib.pyplot as plt
import numpy as np

from PIL import Image
from torchvision import transforms

from model import UNet


# =====================================================
# CONFIGURATION
# =====================================================

MODEL_PATH = "models/burned_area_unet.pth"

TEST_IMAGE = "../../dataset/processed_datasets/burned_area_split/test/images"
TEST_MASK = "../../dataset/processed_datasets/burned_area_split/test/masks"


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
# PICK FIRST TEST IMAGE
# =====================================================

images = sorted(os.listdir(TEST_IMAGE))

for image_name in images[:10]:

    image_path = os.path.join(TEST_IMAGE, image_name)

    mask_path = os.path.join(TEST_MASK, image_name)

    print("Testing:", image_name)


# =====================================================
# LOAD IMAGE
# =====================================================

image = Image.open(image_path).convert("RGB")

image_np = np.array(image)

transform = transforms.ToTensor()

image_tensor = transform(image)

image_tensor = image_tensor.unsqueeze(0)

image_tensor = image_tensor.to(device)


# =====================================================
# LOAD GROUND TRUTH MASK
# =====================================================

gt_mask = Image.open(mask_path)

gt_mask = np.array(gt_mask)


# =====================================================
# PREDICTION
# =====================================================

with torch.no_grad():

    output = model(image_tensor)

    prediction = torch.sigmoid(output)

    prediction = prediction.squeeze().cpu().numpy()


# =====================================================
# THRESHOLD
# =====================================================

prediction_binary = (prediction > 0.5).astype(np.uint8)


# =====================================================
# DISPLAY RESULTS
# =====================================================

plt.figure(figsize=(12, 4))

plt.subplot(1, 3, 1)
plt.imshow(image_np)
plt.title("Original Image")
plt.axis("off")

plt.subplot(1, 3, 2)
plt.imshow(gt_mask, cmap="gray")
plt.title("Ground Truth")
plt.axis("off")

plt.subplot(1, 3, 3)
plt.imshow(prediction_binary, cmap="gray")
plt.title("Prediction")
plt.axis("off")

plt.tight_layout()

plt.show()