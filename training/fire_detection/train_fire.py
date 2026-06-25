"""
====================================================
AeroGuard v2

Fire + Smoke Detection Training
YOLOv8
====================================================
"""

from ultralytics import YOLO

# --------------------------------------------------
# Load YOLOv8 Nano Model
# --------------------------------------------------

model = YOLO("yolov8n.pt")

# --------------------------------------------------
# Train
# --------------------------------------------------

model.train(

    data="../../dataset/fire_smoke_detection/data.yaml",

    epochs=30,

    imgsz=640,

    batch=8,

    device="cpu",

    project="runs",

    name="fire_smoke_model"

)

print("\nTraining Complete")