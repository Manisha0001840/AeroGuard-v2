"""
====================================================
AeroGuard v2
Flask Dashboard
====================================================
"""

from flask import (
    Flask,
    render_template,
    request,
    url_for
)

import os

from datetime import datetime
from overlay_utils import create_overlay
from fire_utils import detect_fire_smoke
from pdf_report import generate_report
from spread_utils import estimate_fire_spread


app = Flask(__name__)

# ------------------------------------------
# Upload Folder
# ------------------------------------------

UPLOAD_FOLDER = "static/uploads"

RESULT_FOLDER = "static/results"

REPORT_FOLDER = "static/reports"

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)

os.makedirs(
    RESULT_FOLDER,
    exist_ok=True
)

os.makedirs(
    REPORT_FOLDER,
    exist_ok=True
)


# ------------------------------------------
# Home Page
# ------------------------------------------

@app.route("/")
def home():

    return render_template(
        "index.html"
    )

# ------------------------------------------
# Upload Route
# ------------------------------------------

@app.route(
    "/predict",
    methods=["POST"]
)
def predict():

    image = request.files["image"]

    save_path = os.path.join(
        UPLOAD_FOLDER,
        image.filename
    )

    image.save(save_path)

    overlay_filename = (
        "overlay_" +
        image.filename
    )

    overlay_path = os.path.join(
        "static/results",
        overlay_filename
    )

    burned_percent = create_overlay(
        save_path,
        overlay_path
    )
# ------------------------------------------
# Fire + Smoke Detection
# ------------------------------------------

    fire_filename = (
        "fire_" +
        image.filename
    )

    fire_result_path = os.path.join(
        "static/results",
        fire_filename
    )

    fire_count, smoke_count = detect_fire_smoke(
        save_path,
        fire_result_path
    )

# ------------------------------------------
# Smart Risk Assessment
# ------------------------------------------

    risk_score = 0

    risk_score += burned_percent

    risk_score += fire_count * 10

    risk_score += smoke_count * 5

    if risk_score < 20:

        risk_level = "LOW"

    elif risk_score < 50:

        risk_level = "MODERATE"

    else:

        risk_level = "HIGH"
# ------------------------------------------
# Recommendations
# ------------------------------------------

    if risk_level == "LOW":

        recommendations = [
            "Continue monitoring area",
            "Schedule satellite recheck",
            "No immediate action required"
        ]

    elif risk_level == "MODERATE":

        recommendations = [
            "Deploy ground inspection team",
            "Monitor smoke expansion",
            "Prepare firefighting resources"
        ]

    else:

        recommendations = [
            "Immediate firefighting response",
            "Restrict public access",
            "Activate emergency protocols"
        ]

# ------------------------------------------
# Precautions
# ------------------------------------------

    precautions = [
        "Avoid affected areas",
        "Follow local authority alerts",
        "Prepare evacuation plan",
        "Keep first aid kit ready"
    ]

    # ------------------------------------------
# Fire Spread Estimation
# ------------------------------------------

    spread_speed, spread_direction, containment_priority, estimated_area = estimate_fire_spread(

        burned_percent,

        fire_count,

        smoke_count

)
# ------------------------------------------
# Analysis Time
# ------------------------------------------

    analysis_time = datetime.now().strftime(
    "%d %b %Y %I:%M %p"
)
#-------------------------------------------
# Generate PDF Report
# ------------------------------------------

    pdf_filename = (
        image.filename.rsplit(".", 1)[0]
        + "_report.pdf"
        )

    pdf_path = os.path.join(
        REPORT_FOLDER,
        pdf_filename
    )

    generate_report(

        pdf_path,

        burned_percent,

        fire_count,

        smoke_count,

        risk_level,

        analysis_time,

        recommendations,

        precautions

    )   
# ------------------------------------------
# Render Result Page
# ------------------------------------------

    return render_template(

        
        "result.html",

        uploaded_image=
        "uploads/" + image.filename,

        overlay_image=
        "results/" + overlay_filename,

        fire_image=
        "results/" + fire_filename,

        burned_percent=
        burned_percent,

        fire_count=
        fire_count,

        smoke_count=
        smoke_count,

        risk_level=
        risk_level,
        
        risk_score=
        risk_score,

        recommendations=
        recommendations,

        precautions=
        precautions,
        
        analysis_time=
        analysis_time,

        pdf_file=
        "reports/" + pdf_filename,
        
        spread_speed=
        spread_speed,

        spread_direction=
        spread_direction,

        containment_priority=
        containment_priority,

        estimated_area=
        estimated_area,
        
    
    

    )
  # ------------------------------------------

    
    # ------------------------------------------
# Download Report
# ------------------------------------------

@app.route("/download/<filename>")

def download_report(filename):

    from flask import send_from_directory

    return send_from_directory(

        REPORT_FOLDER,

        filename,

        as_attachment=True

    )
    
# ------------------------------------------
# Main
# ------------------------------------------

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )