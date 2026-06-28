# AeroGuard v2 – AI-Powered Wildfire Detection & Risk Assessment

## Overview

AeroGuard v2 is an AI-powered wildfire monitoring system that combines deep learning and computer vision to detect wildfire events, estimate burned areas, assess risk levels, and generate actionable recommendations through an interactive Flask web application.

The project integrates multiple AI models to provide a comprehensive wildfire analysis dashboard capable of assisting in early detection and emergency response.

---

## Features

* 🔥 Fire Detection using YOLOv8
* 🌫️ Smoke Detection
* 🌲 Burned Area Segmentation using U-Net
* 📊 Smart Risk Assessment
* 📈 Fire Spread Intelligence
* 🤖 AI-Based Safety Recommendations
* 📄 Automatic PDF Report Generation
* 🖼️ Interactive Web Dashboard
* 📋 Analysis Summary with Key Metrics

---

## Tech Stack

### Programming Language

* Python

### Framework

* Flask

### Deep Learning

* PyTorch
* Ultralytics YOLOv8

### Computer Vision

* OpenCV
* Pillow
* NumPy

### Frontend

* HTML
* CSS
* Jinja2

### Reporting

* ReportLab

---

## Project Workflow

1. Upload an aerial or satellite wildfire image.
2. Detect active fire and smoke using YOLOv8.
3. Estimate burned area using a U-Net segmentation model.
4. Calculate wildfire risk based on AI predictions.
5. Estimate fire spread information.
6. Generate AI recommendations and safety precautions.
7. Export the analysis as a PDF report.

---

## Project Structure

```text
AeroGuard_v2/
│
├── training/
│   ├── fire_detection/
│   └── segmentation/
│
├── dataset/
├── docs/
├── models/
├── app/
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/AeroGuard_v2.git
```

Navigate into the project:

```bash
cd AeroGuard_v2
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment.

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python training/segmentation/app.py
```

Open:

```
http://127.0.0.1:5000
```

---

## Example Output

The dashboard displays:

* Burned Area Percentage
* Fire Count
* Smoke Count
* Risk Assessment
* Fire Spread Intelligence
* AI Recommendations
* Safety Precautions
* Downloadable PDF Report

---

## Future Improvements

* Live CCTV Video Analysis
* Drone-Based Fire Detection
* Real-Time Satellite Monitoring
* Weather API Integration
* GPS-Based Fire Location Mapping
* Email & SMS Alerts
* Mobile Application
* LLM-Based Emergency Recommendations

---

## Models Used

| Task                     | Model  |
| ------------------------ | ------ |
| Fire Detection           | YOLOv8 |
| Smoke Detection          | YOLOv8 |
| Burned Area Segmentation | U-Net  |

---

## Author

**Manisha Kanwar**

B.Tech Computer Science Engineering

AI • Machine Learning • Computer Vision • Deep Learning

---

## License

This project is developed for educational, research, and demonstration purposes.
