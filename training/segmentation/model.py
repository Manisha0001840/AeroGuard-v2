"""
=========================================================
AeroGuard v2

U-Net Model

Purpose:
---------
Detect burned areas from satellite imagery.

Input:
------
RGB Image
(3 x 256 x 256)

Output:
-------
Burned Area Mask
(1 x 256 x 256)
=========================================================
"""

# ------------------------------------------------------
# Import PyTorch
# ------------------------------------------------------

import torch
import torch.nn as nn


# ======================================================
# DOUBLE CONVOLUTION BLOCK
# ======================================================

class DoubleConv(nn.Module):

    """
    Basic building block of U-Net.

    Performs:

    Conv
    ReLU
    Conv
    ReLU

    This helps the network learn image features.
    """

    def __init__(self, in_channels, out_channels):

        super().__init__()

        self.block = nn.Sequential(

            # First convolution
            nn.Conv2d(
                in_channels,
                out_channels,
                kernel_size=3,
                padding=1
            ),

            nn.ReLU(inplace=True),

            # Second convolution
            nn.Conv2d(
                out_channels,
                out_channels,
                kernel_size=3,
                padding=1
            ),

            nn.ReLU(inplace=True)
        )

    def forward(self, x):

        return self.block(x)


# ======================================================
# U-NET MODEL
# ======================================================

class UNet(nn.Module):

    """
    Simplified U-Net.

    Encoder:
        Extract features

    Decoder:
        Reconstruct segmentation mask
    """

    def __init__(self):

        super().__init__()

        # ------------------------------------------
        # Encoder
        # ------------------------------------------

        self.enc1 = DoubleConv(3, 64)

        self.pool1 = nn.MaxPool2d(2)

        self.enc2 = DoubleConv(64, 128)

        self.pool2 = nn.MaxPool2d(2)

        # ------------------------------------------
        # Bottleneck
        # ------------------------------------------

        self.bottleneck = DoubleConv(
            128,
            256
        )

        # ------------------------------------------
        # Decoder
        # ------------------------------------------

        self.up1 = nn.ConvTranspose2d(
            256,
            128,
            kernel_size=2,
            stride=2
        )

        self.dec1 = DoubleConv(
            256,
            128
        )

        self.up2 = nn.ConvTranspose2d(
            128,
            64,
            kernel_size=2,
            stride=2
        )

        self.dec2 = DoubleConv(
            128,
            64
        )

        # ------------------------------------------
        # Final Prediction Layer
        # ------------------------------------------

        self.final = nn.Conv2d(
            64,
            1,
            kernel_size=1
        )

    def forward(self, x):

        # ------------------------------------------
        # Encoder
        # ------------------------------------------

        e1 = self.enc1(x)

        p1 = self.pool1(e1)

        e2 = self.enc2(p1)

        p2 = self.pool2(e2)

        # ------------------------------------------
        # Bottleneck
        # ------------------------------------------

        b = self.bottleneck(p2)

        # ------------------------------------------
        # Decoder
        # ------------------------------------------

        d1 = self.up1(b)

        d1 = torch.cat(
            [d1, e2],
            dim=1
        )

        d1 = self.dec1(d1)

        d2 = self.up2(d1)

        d2 = torch.cat(
            [d2, e1],
            dim=1
        )

        d2 = self.dec2(d2)

        # ------------------------------------------
        # Final Output
        # ------------------------------------------

        output = self.final(d2)

        return output