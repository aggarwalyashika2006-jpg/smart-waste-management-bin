# 🗑️ Smart Waste Management & Bin Level Detection System

An IoT-based Smart Waste Management System that monitors garbage bin fill levels using an Ultrasonic Sensor and provides real-time status updates, alerts, data logging, dashboard visualization, and report generation.

This project demonstrates how smart cities can optimize waste collection operations using IoT, cloud monitoring, and data-driven decision making.

---

## 📌 Project Overview

Traditional waste collection systems follow fixed schedules, resulting in:

* Overflowing bins
* Unnecessary collection trips
* Increased fuel consumption
* Higher operational costs
* Poor resource utilization

This project solves the problem by continuously monitoring bin fill levels and generating alerts when bins require collection.

---

## 🎯 Objectives

* Monitor garbage bin fill levels in real time
* Calculate bin fill percentage
* Detect full bins automatically
* Generate alerts for waste collection
* Store monitoring data in CSV format
* Visualize data using a dashboard
* Generate monitoring reports in PDF format
* Demonstrate IoT concepts used in Smart City solutions

---

## 🏙️ Industry Applications

* Smart Cities
* Municipal Corporations
* Railway Stations
* Airports
* Shopping Malls
* Smart Campuses
* Waste Collection Companies
* Public Infrastructure Monitoring

---

## 🛠️ Technology Stack

### Software

* Python
* Streamlit
* Pandas
* Matplotlib
* ReportLab

### Hardware (Optional)

* ESP32
* HC-SR04 Ultrasonic Sensor
* LEDs
* Buzzer
* LCD/OLED Display

### Simulation Tools

* Wokwi Simulator
* Streamlit Dashboard

---

## ⚙️ System Workflow

```text
Ultrasonic Sensor
        ↓
Distance Measurement
        ↓
ESP32 / Python Processing
        ↓
Fill Percentage Calculation
        ↓
Status Classification
        ↓
Dashboard Update
        ↓
Alert Generation
        ↓
Waste Collection Decision
```

---

## 🏗️ Project Architecture

```text
                +----------------+
                |   Waste Bin    |
                +--------+-------+
                         |
                         v
                +----------------+
                | HC-SR04 Sensor |
                +--------+-------+
                         |
                         v
                +----------------+
                | ESP32 / Python |
                +--------+-------+
                         |
          +--------------+--------------+
          |                             |
          v                             v

   Fill Percentage              Alert Logic

          |                             |
          +--------------+--------------+
                         |
                         v

                Dashboard & Reports
```

---

## 📂 Project Structure

```text
Smart-Waste-Management-Bin-Level-Detection-System/

│
├── arduino_code/
├── python_simulation/
├── dashboard/
├── data/
├── outputs/
├── images/
├── circuit_diagram/
├── reports/
├── docs/
├── README.md
├── requirements.txt
├── main.py
├── dashboard.py
└── generate_report.py
```

---

## 🔌 Hardware Components

| Component | Purpose              |
| --------- | -------------------- |
| ESP32     | Main Controller      |
| HC-SR04   | Distance Measurement |
| Buzzer    | Alert Notification   |
| LEDs      | Status Indication    |
| LCD/OLED  | Local Display        |
| Wi-Fi     | Cloud Connectivity   |

---

## 🔗 Circuit Connections

### HC-SR04

```text
VCC  → 5V
GND  → GND
TRIG → GPIO5
ECHO → GPIO18
```

### LEDs

```text
Green LED  → GPIO25
Yellow LED → GPIO26
Red LED    → GPIO27
```

### Buzzer

```text
Positive → GPIO23
Negative → GND
```

---

## 📊 Fill Percentage Formula

Fill Percentage is calculated using:

```text
Fill % = ((Bin Height - Distance) / Bin Height) × 100
```

### Status Logic

```text
0% - 39%   → EMPTY

40% - 79%  → HALF FULL

80% - 100% → FULL
```

---

## 🚀 Installation

### Move into Project Folder

```bash
cd Smart-Waste-Management-Bin-Level-Detection-System
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run Simulation

```bash
python main.py
```

This will:

* Generate simulated sensor readings
* Calculate fill percentage
* Generate alerts
* Store data in CSV format

---

## 📈 Launch Dashboard

```bash
streamlit run dashboard.py
```

Dashboard Features:

* Real-time Fill Percentage
* Bin Status
* Alert Status
* Historical Data Visualization

---

## 📄 Generate PDF Report

```bash
python generate_report.py
```

Generated File:

```text
reports/Waste_Report.pdf
```

Report Includes:

* Total Readings
* Average Fill Percentage
* Maximum Fill Percentage
* Minimum Fill Percentage
* Full Bin Events
* Alert Count

---

## 📋 Sample Output

```text
Timestamp: 2026-06-11 12:15:21

Distance: 8.4 cm

Fill Percentage: 83.2%

Status: FULL

Alert: YES
```

###

---

## 🌟 Key Features

* Real-Time Waste Monitoring
* Bin Fill Percentage Calculation
* Full Bin Detection
* Alert Generation
* CSV Data Logging
* Dashboard Visualization
* PDF Report Generation
* IoT-Based Smart City Application
* Beginner Friendly
* Industry Relevant

---

## 🔮 Future Enhancements

* GPS Enabled Smart Bins
* Mobile Application
* MQTT Integration
* Node-RED Dashboard
* AI-Based Waste Prediction
* Route Optimization
* Multi-Bin Monitoring System
* Cloud Database Integration

---

## 💼 Skills Demonstrated

* Internet of Things (IoT)
* Embedded Systems
* ESP32 Programming
* Sensor Integration
* Python Development
* Dashboard Development
* Data Analysis
* Report Generation
* GitHub Project Management
* Smart City Solutions

---
Link - https://smart-waste-management-bin-gqeorr5acgz8i9ay3kptd3.streamlit.app/
## 👨‍💻 Author

Yashika Aggarwal

---

## 📜 License

This project is developed for educational and learning purposes.
