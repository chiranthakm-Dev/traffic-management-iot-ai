# 🚦 AI & IoT-Based Traffic Management System

This project presents a **Hybrid IoT and AI-based Traffic Management System** designed for
**collector roads and closed campuses**, developed as part of **Project Centric Learning (PCL)**.

---

## 📌 Project Overview

Traditional traffic management systems primarily focus on highways and urban intersections.
This project addresses **underserved traffic environments** such as:
- Collector roads
- Educational campuses
- Closed or controlled traffic zones

The system integrates:
- IoT-based traffic sensing
- AI-powered video analysis
- Weather-aware traffic adaptation
- Real-time visualization dashboard

---

## ⚠️ Important Note (Public Demo)

> **This public dashboard uses simulated sensor data for demonstration purposes.**

- Real hardware sensors (IR, Ultrasonic, Radar) are implemented using Arduino
- Sensor logic, pin mapping, and circuit design are documented separately
- AI-based vehicle detection using YOLOv5 is implemented offline

This approach ensures **safe public deployment** while preserving **real-world system architecture**.

---

## 🧠 System Architecture

The system follows a layered architecture:
1. **IoT Layer** – IR, Ultrasonic, Radar sensors
2. **Edge Layer** – NodeMCU ESP8266
3. **AI Layer** – YOLOv5 + OpenCV for vehicle detection
4. **Visualization Layer** – Streamlit dashboard

📁 Architecture, UML, and Data Flow diagrams are available in the `docs/` folder.

---

## 🔌 Hardware Components

| Component | Purpose |
|--------|--------|
| NodeMCU ESP8266 | Sensor interfacing & communication |
| IR Sensor | Vehicle detection |
| HC-SR04 Ultrasonic Sensor | Traffic density |
| RCWL-0516 Radar Sensor | Speed / motion detection |
| LEDs | Traffic signal simulation |

📁 Arduino code available in `hardware/arduino/`.

---

## 🤖 AI & Video Analytics

- YOLOv5 used for vehicle detection (car, bike, bus, truck)
- OpenCV used for frame processing and annotation
- Density estimation from frame-wise vehicle counts
- Output includes annotated video and summary metrics

📁 Code available in the `ai/` folder.

---

## 📊 Dashboard Features

Built using **Streamlit**:
- User Dashboard
- Admin Dashboard
- Traffic & Weather View
- Auto-refreshing metrics
- Historical trend visualizations

---

## 🚀 Running the Project Locally

```bash
pip install -r requirements.txt
streamlit run app.py