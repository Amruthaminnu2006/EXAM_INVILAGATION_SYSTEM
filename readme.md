# AI Face Recognition Exam Monitoring System 👁️

> Real-Time AI-Powered Exam Monitoring using Computer Vision and Deep Learning

## 📌 Overview

The AI Face Recognition Exam Monitoring System is a real-time
computer vision-based solution designed to automate exam
monitoring and identify potentially suspicious activities
during examinations.

The system uses multiple camera feeds, student detection and
tracking, gaze estimation, behavior analysis, and suspicion
scoring to support automated examination monitoring.

---

## ✨ Key Features

- 🎥 Multi-Camera Exam Monitoring
- 🆔 Student ID Assignment and Tracking
- 👥 Multi-Face Detection
- 👁️ Gaze Estimation
- 🧠 Behavior Analysis
- 🚨 Suspicious Activity Detection
- 📊 Suspicion Scoring
- 📺 Real-Time Monitoring
- 🔍 Front and Back Camera Validation

---

## 🏗️ System Architecture

The system processes examination video feeds through multiple
stages including object detection, tracking, behavioral analysis,
suspicion scoring, and visualization.

### Architecture

```text
Front Camera Video ──┐
                     │
                     ▼
              YOLOv8 Detection
                     │
                     ▼
              ByteTrack Tracking
                     │
                     ▼
              Gaze Estimation
                     │
                     ▼
              Behavior Analysis
                     │
                     ▼
              Suspicion Scoring
                     │
                     ▼
             Visualization Layer
                     │
              ┌──────┴──────┐
              ▼             ▼
        Flask Dashboard   Real-Time
                          Monitoring

Back Camera Video ───────► Validation
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| **Python** | Core development |
| **YOLOv8** | Object detection |
| **ByteTrack** | Object tracking |
| **OpenCV** | Computer vision and video processing |
| **CNN** | Deep learning |
| **TensorFlow** | Deep learning framework |
| **Flask** | Dashboard and visualization |

---

## 🔄 System Pipeline

```text
Camera Feeds
     │
     ▼
Object Detection
    YOLOv8
     │
     ▼
Object Tracking
   ByteTrack
     │
     ▼
Gaze Estimation
     │
     ▼
Behavior Analysis
     │
     ▼
Suspicion Scoring
     │
     ▼
Visualization Layer
     │
     ├── Flask Dashboard
     │
     └── Real-Time Monitoring
```

---

## 📸 Results

### 🏗️ System Architecture

The architecture illustrates the complete examination monitoring
pipeline, including front and back camera inputs, YOLOv8-based
object detection, ByteTrack tracking, gaze estimation, behavior
analysis, suspicion scoring, and the visualization/dashboard layer.

<img width="549" height="284" alt="System Architecture" src="https://github.com/user-attachments/assets/ee315aed-7006-4738-9767-bc8fcbb295a1">

---

### 🚨 Suspicious Detection

The system monitors students from the front and back camera feeds
and detects potentially suspicious activities using the
tracking and behavioral analysis pipeline.

<img width="573" height="290" alt="Suspicious Detection" src="https://github.com/user-attachments/assets/54afdf13-a064-4cdd-bbc7-315f8b7ebd45">

---

### 🆔 Student ID Assignment and Monitoring

Students are assigned unique IDs and monitored using the front
camera, while the back camera is used for additional validation
of the monitored examination environment.

<img width="533" height="284" alt="Student ID Assignment and Monitoring" src="https://github.com/user-attachments/assets/49f020d8-f7cc-4666-b6ba-2a45b566f7b9">

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
cd EXAM_INVILAGATION_SYSTEM
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Application

```bash
python YOUR_MAIN_FILE.py
```

> Replace `YOUR_MAIN_FILE.py` with the actual entry-point file
> used by the project.

---

## 👩‍💻 My Contribution

- Contributed to the computer vision-based examination
  monitoring pipeline.
- Worked on student detection and tracking.
- Contributed to gaze and behavioral analysis.
- Worked on suspicious activity detection.
- Contributed to the monitoring and visualization workflow.

> Update these points to accurately reflect your individual contribution.

---

## 🔮 Future Improvements

- Advanced behavioral analysis
- Improved suspicion scoring
- Cross-camera identity tracking
- Real-time monitoring analytics
- Automated examination reports
- Improved false-positive handling
- Cloud-based deployment

---

## 📚 Project Information

**Project Type:** AI / Computer Vision / Deep Learning

**Domain:** Automated Examination Monitoring

**Technologies:**  
`Python` `YOLOv8` `ByteTrack` `OpenCV` `CNN` `TensorFlow` `Flask`
