"""
Test U-Net Model
"""

import torch

from segmentation.model import UNet

# Create model
model = UNet()

# Create dummy RGB image
dummy_image = torch.randn(
    1,
    3,
    256,
    256
)

# Run through network
output = model(dummy_image)

print()
print("Input Shape :", dummy_image.shape)
print("Output Shape:", output.shape)
