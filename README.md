# 🔥 AeroGuard v2
### AI-Powered Wildfire Detection & Risk Assessment System

<p align="center">

![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python)
![PyTorch](https://img.shields.io/badge/PyTorch-Deep%20Learning-red?style=for-the-badge&logo=pytorch)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Object%20Detection-purple?style=for-the-badge)
![Flask](https://img.shields.io/badge/Flask-Web%20Application-black?style=for-the-badge&logo=flask)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green?style=for-the-badge&logo=opencv)
![License](https://img.shields.io/badge/License-Educational-orange?style=for-the-badge)

</p>

<p align="center">

### Detect • Analyze • Assess • Respond

**An AI-powered wildfire monitoring system that combines Computer Vision, Deep Learning, and Web Technologies to detect fire, identify smoke, estimate burned areas, assess wildfire risk, and generate intelligent emergency reports.**

</p>

---

# 📖 Overview

Wildfires have become one of the most destructive natural disasters, causing severe environmental damage, biodiversity loss, economic impact, and threats to human life. Early wildfire detection and rapid response are essential to minimizing these impacts.

**AeroGuard v2** is an AI-powered wildfire monitoring platform designed to assist in the early identification and assessment of wildfire incidents using deep learning and computer vision.

Unlike conventional systems that only detect fire, AeroGuard integrates **multiple AI models** into a single intelligent pipeline capable of:

- 🔥 Detecting active fire
- 🌫️ Detecting smoke
- 🌲 Segmenting burned land
- 📊 Assessing wildfire severity
- 📈 Estimating fire spread intelligence
- 🤖 Generating AI-based recommendations
- 📄 Producing downloadable PDF reports

The entire system is deployed through a user-friendly Flask web dashboard, enabling users to upload aerial or satellite images and receive an instant AI-generated wildfire assessment.

---

# 🚀 Key Features

## 🔥 Fire Detection

- Detects active wildfire regions using a trained **YOLOv8 Object Detection Model**
- Identifies multiple fire instances within a single image
- Generates annotated detection results with bounding boxes

---

## 🌫️ Smoke Detection

- Detects visible smoke clouds
- Counts smoke regions separately from fire
- Improves early wildfire identification

---

## 🌲 Burned Area Segmentation

- Uses a custom **U-Net Semantic Segmentation Model**
- Estimates the percentage of burned land
- Generates burned-area overlay visualization

---

## 📊 Smart Risk Assessment

Automatically evaluates wildfire severity using multiple AI outputs including:

- Burned Area Percentage
- Fire Count
- Smoke Count

The system classifies wildfire risk into:

- 🟢 Low
- 🟠 Moderate
- 🔴 High

---

## 📈 Fire Spread Intelligence

Provides an estimated analysis including:

- Estimated Spread Speed
- Spread Direction
- Containment Priority
- Estimated Impact Area

---

## 🤖 AI Recommendations

Based on detected wildfire severity, AeroGuard automatically suggests emergency response actions such as:

- Deploy firefighting teams
- Restrict public access
- Prepare evacuation routes
- Monitor smoke expansion

---

## 📄 Automatic PDF Report Generation

After every analysis, AeroGuard generates a downloadable PDF report containing:

- Analysis Time
- Fire Count
- Smoke Count
- Burned Area Percentage
- Risk Assessment
- AI Recommendations
- Safety Precautions

---

## 🌐 Interactive Dashboard

A modern Flask-based dashboard providing:

- Image Upload Interface
- Original Image Preview
- Burned Area Overlay
- Fire & Smoke Detection Results
- Risk Assessment Dashboard
- AI Recommendations
- Fire Spread Intelligence
- Analysis Summary

---

# 📸 Project Preview

## 🏠 Home Page

<p align="center">

<img src="screenshots/home_page.png" width="90%">

</p>

---

## 📊 Wildfire Analysis Dashboard

<p align="center">

<img src="screenshots/dashboard.png" width="95%">

</p>

---

## 🔥 Fire & Smoke Detection

<p align="center">

<img src="screenshots/fire_detection.png" width="70%">

</p>

---

## 🌲 Burned Area Overlay

<p align="center">

<img src="screenshots/burned_overlay.png" width="70%">

</p>

---

## 📄 Generated PDF Report

<p align="center">

<img src="screenshots/pdf_report.png" width="70%">

</p>

---

# ⭐ Why AeroGuard?

Unlike traditional wildfire detection systems that perform only one task, **AeroGuard v2** integrates multiple AI capabilities into a single end-to-end solution.

| Feature | AeroGuard v2 |
|----------|--------------|
| Fire Detection | ✅ |
| Smoke Detection | ✅ |
| Burned Area Segmentation | ✅ |
| Risk Assessment | ✅ |
| Fire Spread Intelligence | ✅ |
| AI Recommendations | ✅ |
| PDF Report Generation | ✅ |
| Interactive Dashboard | ✅ |

---

# 🛠️ Technologies Used

## Programming Language

- Python

## Deep Learning

- PyTorch
- YOLOv8
- U-Net

## Computer Vision

- OpenCV
- Pillow
- NumPy

## Web Framework

- Flask
- HTML
- CSS
- Jinja2

## Reporting

- ReportLab

## Version Control

- Git
- GitHub

---
# 🏗️ System Architecture

AeroGuard v2 combines multiple AI models into a unified wildfire analysis pipeline. Each module performs a specialized task, and together they provide a complete wildfire assessment.

```text
                          ┌────────────────────────┐
                          │   User Uploads Image   │
                          └────────────┬───────────┘
                                       │
                                       ▼
                         ┌─────────────────────────┐
                         │ Flask Web Application   │
                         └────────────┬────────────┘
                                      │
                 ┌────────────────────┼────────────────────┐
                 ▼                    ▼                    ▼
        ┌────────────────┐   ┌────────────────┐   ┌────────────────┐
        │ YOLOv8 Model   │   │ U-Net Model    │   │ Image Handler  │
        │ Fire Detection │   │ Burned Area    │   │ OpenCV/Pillow  │
        └───────┬────────┘   └──────┬─────────┘   └────────────────┘
                │                   │
                ▼                   ▼
      Fire & Smoke Count      Burned Area %
                │                   │
                └──────────┬────────┘
                           ▼
                 Risk Assessment Engine
                           │
                           ▼
              Fire Spread Intelligence
                           │
                           ▼
         AI Recommendations & Safety Guide
                           │
                           ▼
        Dashboard + Downloadable PDF Report
```

---

# 🔄 Complete Workflow

The AeroGuard workflow follows these sequential steps:

### Step 1 – Image Upload

The user uploads a wildfire image through the Flask web interface.

Supported images include:

- Drone imagery
- Satellite imagery
- Forest surveillance images
- Wildfire photographs

---

### Step 2 – Image Processing

The uploaded image is processed using:

- OpenCV
- Pillow
- NumPy

The image is resized and prepared for inference.

---

### Step 3 – Fire & Smoke Detection

The processed image is passed to the **YOLOv8 Object Detection Model**.

Outputs:

- Fire Detection
- Smoke Detection
- Bounding Boxes
- Number of Fire Instances
- Number of Smoke Instances

---

### Step 4 – Burned Area Segmentation

The same image is simultaneously processed using the trained **U-Net Semantic Segmentation Model**.

Outputs:

- Burned Area Mask
- Burned Area Overlay
- Burned Area Percentage

---

### Step 5 – Smart Risk Assessment

The wildfire severity is calculated using:

- Burned Area Percentage
- Fire Count
- Smoke Count

The system then assigns:

- 🟢 LOW Risk
- 🟠 MODERATE Risk
- 🔴 HIGH Risk

---

### Step 6 – Fire Spread Intelligence

Additional wildfire statistics are generated:

- Estimated Spread Speed
- Spread Direction
- Containment Priority
- Estimated Impact Area

---

### Step 7 – AI Recommendations

The application automatically suggests emergency actions based on the wildfire severity.

Examples include:

- Deploy firefighting teams
- Restrict public access
- Prepare evacuation routes
- Continuous monitoring

---

### Step 8 – Dashboard Visualization

All outputs are displayed in an interactive dashboard including:

- Original Image
- Fire Detection
- Burned Area Overlay
- Risk Assessment
- Analysis Summary
- Recommendations

---

### Step 9 – PDF Report Generation

A complete wildfire report is generated containing:

- Analysis Time
- Fire Count
- Smoke Count
- Burned Area
- Risk Level
- Recommendations
- Safety Precautions

---

# 📂 Project Structure

```
AeroGuard_v2
│
├── app
│
├── dataset
│
├── docs
│
├── training
│   │
│   ├── fire_detection
│   │   ├── runs
│   │   ├── yolov8n.pt
│   │   └── ...
│   │
│   └── segmentation
│       │
│       ├── models
│       │   └── burned_area_unet.pth
│       │
│       ├── static
│       │
│       ├── templates
│       │
│       ├── app.py
│       ├── fire_utils.py
│       ├── overlay_utils.py
│       ├── spread_utils.py
│       ├── pdf_report.py
│       └── ...
│
├── screenshots
│
├── requirements.txt
│
├── README.md
│
└── .gitignore
```

---

# 🧠 AI Models Used

| Task | Model |
|------|-------|
| Fire Detection | YOLOv8 |
| Smoke Detection | YOLOv8 |
| Burned Area Segmentation | U-Net |
| Image Processing | OpenCV |
| Risk Assessment | Rule-Based AI |

---

# 🛠️ Technology Stack

| Category | Technologies |
|-----------|--------------|
| Programming | Python |
| Web Framework | Flask |
| Deep Learning | PyTorch |
| Object Detection | YOLOv8 |
| Segmentation | U-Net |
| Computer Vision | OpenCV |
| Image Processing | Pillow |
| Numerical Computing | NumPy |
| PDF Generation | ReportLab |
| Version Control | Git & GitHub |

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/Manisha0001840/AeroGuard-v2.git
```

---

## Navigate into Project

```bash
cd AeroGuard-v2
```

---

## Create Virtual Environment

```bash
python -m venv .venv
```

---

## Activate Environment

### Windows

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run the Application

```bash
cd training/segmentation

python app.py
```

---

## Open Browser

```
http://127.0.0.1:5000
```

---

# 📦 Required Libraries

Major libraries used:

- Flask
- PyTorch
- OpenCV
- NumPy
- Pillow
- Ultralytics
- ReportLab
- Jinja2

---

# 📸 Application Output

After uploading a wildfire image, AeroGuard automatically generates:

✅ Fire Detection

✅ Smoke Detection

✅ Burned Area Overlay

✅ Burned Area Percentage

✅ Risk Assessment

✅ Fire Spread Intelligence

✅ AI Recommendations

✅ Safety Precautions

✅ Downloadable PDF Report

---

# 📊 Sample Analysis Output

Below is an example of the AI-generated wildfire analysis.

| Parameter | Example Output |
|-----------|---------------|
| Burned Area | 31.42% |
| Fire Count | 2 |
| Smoke Count | 1 |
| Risk Level | HIGH |
| Spread Speed | Fast |
| Spread Direction | North-East |
| Containment Priority | High |
| Estimated Burned Area | 31.42% |

---

# 🤖 AI Recommendations

Based on the detected wildfire severity, AeroGuard automatically generates intelligent recommendations.

### Example Recommendations

- 🚒 Deploy firefighting response teams immediately.
- 🚧 Restrict public access to affected regions.
- 🚁 Monitor fire spread using aerial surveillance.
- 🛰️ Schedule continuous satellite monitoring.
- ⚠️ Notify local emergency response authorities.

---

# 🛡️ Safety Precautions

The system also generates safety precautions for emergency responders and nearby communities.

Examples include:

- Avoid entering active wildfire zones.
- Follow evacuation orders from local authorities.
- Maintain a safe distance from smoke.
- Wear protective equipment during rescue operations.
- Keep emergency medical supplies available.

---

# 🎯 Skills Demonstrated

This project demonstrates practical experience in multiple domains of Artificial Intelligence and Software Engineering.

### Artificial Intelligence

- Deep Learning
- Computer Vision
- Object Detection
- Semantic Segmentation
- Image Processing
- AI Model Integration

### Software Engineering

- Flask Web Development
- Modular Python Development
- REST-based Workflow
- Project Organization
- Documentation
- Git & GitHub

### Machine Learning

- Model Inference
- Dataset Processing
- Prediction Pipelines
- Performance Evaluation

### Tools & Libraries

- PyTorch
- YOLOv8
- OpenCV
- Pillow
- NumPy
- ReportLab
- HTML
- CSS
- Jinja2

---

# 🌍 Real-World Applications

AeroGuard v2 can be adapted for multiple real-world scenarios.

- 🌲 Forest Fire Monitoring
- 🚁 Drone-Based Wildfire Detection
- 🛰️ Satellite Image Analysis
- 🏞️ National Park Surveillance
- 🌾 Agricultural Fire Monitoring
- 🏭 Industrial Hazard Detection
- 🚒 Emergency Response Systems
- 🌍 Environmental Monitoring

---

# 🚀 Future Enhancements

The current version demonstrates the core AI pipeline. Future versions can include:

### 🌐 Real-Time Monitoring

- Live CCTV Analysis
- Drone Video Analysis
- Live Camera Streams

---

### 🛰️ Satellite Integration

- NASA FIRMS API
- Google Earth Engine
- Sentinel-2 Imagery
- Landsat Data

---

### 🌦️ Weather Intelligence

- Wind Speed Prediction
- Temperature Analysis
- Humidity Monitoring
- Weather API Integration

---

### 📍 Smart Mapping

- GPS Fire Location
- Interactive GIS Maps
- Heatmap Visualization
- Fire Spread Simulation

---

### 📱 Alert System

- SMS Alerts
- Email Notifications
- Push Notifications
- Emergency Contact Integration

---

### ☁️ Cloud Deployment

- Docker
- Azure
- AWS
- Google Cloud
- Render
- Railway

---

### 🤖 Advanced AI

- Fire Growth Prediction
- LLM-powered Emergency Suggestions
- Resource Allocation Optimization
- Multi-class Wildfire Classification

---

# 💡 Challenges Faced

During the development of AeroGuard v2, several practical challenges were encountered.

- Preparing and organizing wildfire datasets.
- Integrating multiple AI models into one application.
- Processing large aerial images efficiently.
- Combining segmentation and object detection results.
- Building an intuitive web dashboard.
- Generating dynamic PDF reports.
- Managing project structure and dependencies.

Each challenge provided valuable hands-on experience in AI system development and software engineering.

---

# 📚 Key Learnings

This project strengthened my understanding of:

- Deep Learning workflows
- YOLOv8 Object Detection
- Semantic Segmentation using U-Net
- Flask application development
- OpenCV image processing
- AI model deployment
- Modular Python programming
- Git & GitHub workflows
- Technical documentation
- End-to-end AI application development

---

# 📈 Project Highlights

- ✅ End-to-End AI Application
- ✅ Multi-Model Integration
- ✅ Interactive Dashboard
- ✅ Burned Area Segmentation
- ✅ Fire & Smoke Detection
- ✅ Automated PDF Reporting
- ✅ Intelligent Risk Assessment
- ✅ Modular Codebase
- ✅ GitHub Ready
- ✅ Resume Project

---

# 👩‍💻 Author

## Manisha Kanwar

**B.Tech Computer Science Engineering**

Passionate about:

- Artificial Intelligence
- Machine Learning
- Computer Vision
- Deep Learning
- Full-Stack Development

### Connect with Me

**GitHub**

https://github.com/Manisha0001840

**LinkedIn**

> Replace this with your LinkedIn profile URL.

---

# 🤝 Contributing

Contributions, suggestions, and feedback are always welcome.

If you'd like to improve AeroGuard v2:

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Submit a Pull Request.

---

# 📜 License

This project is intended for **educational, research, and portfolio purposes**.

You are welcome to use the code for learning and experimentation with appropriate attribution.

---

# ⭐ Support the Project

If you found this project useful or interesting:

⭐ Star this repository

🍴 Fork the repository

🛠️ Contribute to future improvements

---

# 🙏 Acknowledgements

Special thanks to the open-source community and the developers of:

- Ultralytics YOLOv8
- PyTorch
- OpenCV
- Flask
- ReportLab
- NumPy
- Pillow

whose tools and libraries made this project possible.

---

<p align="center">

### 🔥 AeroGuard v2

**Detect • Analyze • Assess • Respond**

Built with ❤️ using **Python**, **YOLOv8**, **U-Net**, **Flask**, **PyTorch**, and **OpenCV**.

</p>