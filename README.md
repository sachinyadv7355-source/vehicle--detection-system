# Vehicle Detection System

A deep learning-based vehicle detection system implemented using YOLO and OpenCV to detect and track vehicles in real-time video streams.

## Features
* Real-time vehicle detection
* Traffic monitoring capabilities

## How to Run
1. Install dependencies: `pip install opencv-python` (and whatever else you used, like `ultralytics` for YOLO)
2. Run the application: `python app.py`
3. # Auto-Guard: Real-Time Vehicle Detection System

Auto-Guard is an enterprise-grade, desktop-based real-time computer vision application engineered to automate object tracking, spatial bounding estimation, and vehicle analytics through a streamlined graphic layout. The system abstracts the complexities of deep learning models into a responsive edge-hosted utility that processes both live webcam feeds and archival video files.

Built using **PyQt6** for thread-safe UI rendering and **Ultralytics YOLOv8** for edge-optimized neural network inference, the project maintains strict physical separation between interface updates and heavy computational tasks using custom asynchronous execution workers (`QThread`).

---

## 🚀 Core Features

- **Multi-Threaded Engine Architecture:** Complete isolation of computation-heavy tasks (OpenCV frame decoding, matrix mutations, and neural network calculations) away from the main Qt event loop to ensure continuous layout stability.
- **Real-Time Visual Overlays:** Low-latency rendering of bounding boxes and track annotations plotted frame-by-frame directly over the raw pixel streams.
- **Dynamic Dashboard Telemetry:** Instantaneous numeric object analytics displayed in the UI viewport window without manual evaluation bias.
- **Robust Resource Management:** Implements absolute hardware fallback wrappers and clean thread lifecycle shutdowns to eliminate memory leaks or orphan background tasks.

---

## 🛠️ Technical Stack

- **GUI Framework:** PyQt6
- **Computer Vision Engine:** OpenCV (cv2)
- **Deep Learning Model Architecture:** Ultralytics YOLOv8 (yolov8n)
- **Deployment Platform:** PyInstaller Standalone Executable Compiler

---

## 📦 Installation & Setup

### 1. Clone the Repository
```bash
git clone [https://github.com/sachinyadv7355-source/vehicle--detection-system.git](https://github.com/sachinyadv7355-source/vehicle--detection-system.git)
cd vehicle--detection-system
