# 🚶 Pedestrian Detection and Tracking System

A real-time AI-powered pedestrian analytics system built using **YOLOv8**, **ByteTrack**, and **OpenCV**. The system detects, tracks, and analyzes pedestrians from video streams by providing features such as trajectory tracking, speed estimation, direction detection, restricted zone monitoring, heatmaps, and a live analytics dashboard.

---

## 📌 Features

- 🎯 Real-time Pedestrian Detection using YOLOv8
- 👥 Multi-Object Tracking using ByteTrack
- 🆔 Unique ID assignment for every pedestrian
- 📍 Trajectory Tracking
- 🚶 Speed Estimation
- 🔄 Entry & Exit Counting
- 🚫 Restricted Zone Monitoring
- 🌡️ Heatmap Generation
- 🧭 Direction Detection
- 📊 Live Analytics Dashboard
- 🎥 Video File Support

---

## 📷 Demo

> Add your screenshots or GIFs here.

| Detection | Heatmap | Dashboard |
|-----------|----------|-----------|
| ![](assets/tracking.png) | ![](assets/heatmap.png) | ![](assets/dashboard.png) |

---

## 🏗️ System Architecture

```text
                    Video Input
                         │
                         ▼
               YOLOv8 Pedestrian Detection
                         │
                         ▼
               ByteTrack Multi-Object Tracker
                         │
                         ▼
                 Trajectory Manager
                         │
      ┌──────────────────┼───────────────────┐
      ▼                  ▼                   ▼
 Speed Estimation   Direction Detection   Entry/Exit Counter
      │                  │                   │
      └──────────────┬───┴───────────────────┘
                     ▼
             Restricted Zone Monitor
                     │
                     ▼
             Heatmap Generation
                     │
                     ▼
          Live Analytics Dashboard
                     │
                     ▼
              Annotated Video Output
```

---

## 📂 Project Structure

```text
Pedestrian-Tracking/
│
├── assets/
│
├── input/
│
├── models/
│
├── output/
│
├── src/
│   ├── main.py
│   ├── detector.py
│   ├── tracker.py
│   ├── trajectory.py
│   ├── speed.py
│   ├── counter.py
│   ├── zone.py
│   ├── heatmap.py
│   ├── direction.py
│   ├── dashboard.py
│   ├── visualizer.py
│   └── utils.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🛠️ Tech Stack

- Python 3.10+
- YOLOv8 (Ultralytics)
- ByteTrack
- OpenCV
- NumPy
- Supervision

---

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Pedestrian-Tracking.git
cd Pedestrian-Tracking
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux/macOS

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 📥 Download YOLOv8 Model

The YOLO model is not included in this repository because of GitHub's file size limitations.

Install Ultralytics:

```bash
pip install ultralytics
```

The first execution will automatically download:

```text
yolov8n.pt
```

Alternatively, download it manually and place it in the project directory.

---

## 🎥 Input

Place your test videos inside:

```text
input/
```

Example:

```text
input/
└── sample.mp4
```

> **Note:** Input videos are ignored by Git to keep the repository lightweight.

---

## ▶️ Run the Project

```bash
python src/main.py
```

---

## 📊 Analytics Provided

- Pedestrian Detection
- Multi Object Tracking
- Unique Person IDs
- Trajectory Visualization
- Speed Estimation
- Entry & Exit Counter
- Restricted Zone Detection
- Heatmap Visualization
- Direction Detection
- Live Dashboard

---

## 📈 Dashboard

The dashboard displays:

- Current Pedestrian Count
- Total Entered
- Total Exited
- Average Speed
- Number of People Inside Restricted Zone
- Current FPS
- Heatmap Status

---

## 🌡️ Heatmap

The system generates a real-time pedestrian density heatmap.

Color Representation:

| Color | Density |
|--------|---------|
| 🔵 Blue | Low |
| 🟡 Yellow | Medium |
| 🔴 Red | High |

---

## 🎯 Future Improvements

- Dwell Time Detection
- Alert Management System
- Crowd Density Estimation
- Multi-Zone Monitoring
- Region of Interest (ROI)
- CSV Analytics Export
- Annotated Video Saving
- Webcam Support
- RTSP/IP Camera Support
- Flask/FastAPI Dashboard
- Docker Deployment

---

## 📊 Current Status

| Module | Status |
|---------|--------|
| YOLOv8 Detection | ✅ |
| ByteTrack Tracking | ✅ |
| Trajectory Tracking | ✅ |
| Speed Estimation | ✅ |
| Entry/Exit Counter | ✅ |
| Restricted Zone Detection | ✅ |
| Heatmap Generation | ✅ |
| Direction Detection | ✅ |
| Analytics Dashboard | ✅ |

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository.
2. Create a feature branch.

```bash
git checkout -b feature-name
```

3. Commit your changes.

```bash
git commit -m "Added new feature"
```

4. Push to GitHub.

```bash
git push origin feature-name
```

5. Open a Pull Request.

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Yash**

B.Tech CSE Student

Interested in Artificial Intelligence, Computer Vision, and Full Stack Development.

---

## ⭐ Show Your Support

If you found this project useful, consider giving it a ⭐ on GitHub!
