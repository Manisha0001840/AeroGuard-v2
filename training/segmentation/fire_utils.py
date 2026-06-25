"""
====================================================
AeroGuard v2

Fire Detection Utility
YOLOv8
====================================================
"""

from ultralytics import YOLO

# --------------------------------------------------
# Load YOLO Model Once
# --------------------------------------------------

model = YOLO(
    "../fire_detection/runs/detect/runs/fire_smoke_model/weights/best.pt"
)

print("YOLO Model Loaded")


# --------------------------------------------------
# Detect Fire & Smoke
# --------------------------------------------------

def detect_fire_smoke(

    image_path,

    save_path

):

    results = model.predict(

        source=image_path,

        conf=0.25,

        save=False

    )

    result = results[0]

    plotted = result.plot()

    import cv2

    cv2.imwrite(
        save_path,
        plotted
    )

    fire_count = 0
    smoke_count = 0

    for box in result.boxes:

        cls_id = int(
            box.cls[0]
        )

        class_name = (
            result.names[cls_id]
        )

        if class_name == "Fire":

            fire_count += 1

        elif class_name == "Smoke":

            smoke_count += 1

    return (

        fire_count,

        smoke_count

    )