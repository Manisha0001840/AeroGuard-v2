"""
====================================================
AeroGuard v2

Overlay Utility

Reusable U-Net Overlay Function
====================================================
"""

import cv2
import torch
import numpy as np

from PIL import Image

from model import UNet


# --------------------------------------------------
# Load Model Once
# --------------------------------------------------

MODEL_PATH = "models/burned_area_unet.pth"

device = torch.device("cpu")

model = UNet()

model.load_state_dict(
    torch.load(
        MODEL_PATH,
        map_location=device
    )
)

model.eval()


# --------------------------------------------------
# Overlay Function
# --------------------------------------------------

def create_overlay(

    image_path,

    save_path

):

    image = Image.open(
        image_path
    ).convert("RGB")

    original = np.array(image)

    image = image.resize(
        (256, 256)
    )

    image_np = np.array(image)

    image_tensor = (
        torch.tensor(image_np)
        .permute(2, 0, 1)
        .float()
        / 255.0
    )

    image_tensor = (
        image_tensor
        .unsqueeze(0)
    )

    with torch.no_grad():

        prediction = model(
            image_tensor
        )

        prediction = torch.sigmoid(
            prediction
        )

        prediction = (
            prediction
            .squeeze()
            .numpy()
        )

    mask = (
        prediction > 0.5
    ).astype(np.uint8)

    burned_pixels = np.sum(mask)

    total_pixels = mask.size

    burned_percent = (
        burned_pixels /
        total_pixels
    ) * 100

    coords = np.column_stack(
        np.where(mask > 0)
    )

    overlay = original.copy()

    if len(coords) > 0:

        y_min, x_min = (
            coords.min(axis=0)
        )

        y_max, x_max = (
            coords.max(axis=0)
        )

        h, w = overlay.shape[:2]

        scale_x = w / 256
        scale_y = h / 256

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

    overlay_bgr = cv2.cvtColor(
        overlay,
        cv2.COLOR_RGB2BGR
    )

    cv2.imwrite(
        save_path,
        overlay_bgr
    )

    return round(
        burned_percent,
        2
    )