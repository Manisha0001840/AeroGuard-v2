"""
Test Dataset Loader
"""

from segmentation.dataset import BurnedAreaDataset

dataset = BurnedAreaDataset(
    image_dir="dataset/processed_datasets/burned_area_split/train/images",
    mask_dir="dataset/processed_datasets/burned_area_split/train/masks"
)

print()

print("Dataset Size:", len(dataset))

image, mask = dataset[0]

print()

print("Image Shape:", image.shape)
print("Mask Shape :", mask.shape)

print()
print("Loader Working Successfully")