"""
====================================================
AeroGuard v2

Fire + Smoke Prediction
YOLOv8
====================================================
"""

# --------------------------------------------------
# Import YOLO
# --------------------------------------------------

from ultralytics import YOLO

# --------------------------------------------------
# Load Trained Model
# --------------------------------------------------

model = YOLO(
    "runs/detect/runs/fire_smoke_model/weights/best.pt"
)

print("Model Loaded Successfully")


# --------------------------------------------------
# Test Image
# --------------------------------------------------

image_path = "../../dataset/fire_smoke_detection/test/images"

# --------------------------------------------------
# Predict
# --------------------------------------------------

results = model.predict(

    source=image_path,

    conf=0.25,

    save=True,

    project="results",

    name="prediction"

)

print("\nPrediction Complete")

print(
    "\nResults Saved To:\n"
    "results/prediction"
)