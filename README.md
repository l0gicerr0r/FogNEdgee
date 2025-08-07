
# Real-Time Biometric Monitoring System using Fog-Edge-Cloud Architecture

 Project Overview

This project implements a real-time biometric monitoring system for construction workers using a three-tier Fog and edge architecture.

The system is designed to monitor health parameters such as heart rate, temperature, stress, fatigue, and more using simulated IoT wearables. The architecture enables fast on-site alerting using edge and fog computing, while using Microsoft Azure IoT Hub for secure cloud connectivity and data analysis.

---

 Architecture Layers

- Edge Layer: Simulated sensors and preprocessing (Python script).
- Fog Layer: Local real-time analysis to detect health anomalies.
- Cloud Layer (Azure): Telemetry ingestion, storage, and device management via Azure IoT Hub.

---

 Project Files

- `construction_iot_simulator.py`: Main Python script simulating data generation, processing, analysis, and telemetry.
- `README.md`: Project documentation and instructions.
- requirement.txt file
---

 How to Run the Code

### 1. ✅ Prerequisites

Make sure you have:

- Python 3.8+
- Azure IoT Hub (with a registered device)
- Your device connection string (from Azure)
- Installed Python packages:
  ```bash
  pip install azure-iot-device
  ```

### 2. Update the Azure Connection String

Open `construction_iot_simulator.py` and replace:

```python
CONNECTION_STRING = "Your Azure IoT device connection string here"
```

with your actual connection string from Azure IoT Hub → Devices → Connection String.

### 3. ▶️ Run the Script

```bash
python construction_iot_simulator.py
```

You’ll see:

- Raw biometric data (simulated)
- Preprocessed data (edge layer)
- Analyzed output with alert flags (fog layer)
- Sent message confirmation (to Azure IoT Hub)

---

##  Azure IoT Hub Monitoring

To view incoming telemetry from your device in real time:

```bash
az iot hub monitor-events --hub-name <YourIoTHubName> --device-id <YourDeviceId>
```

---

## 📊 Features Demonstrated

- Biometric data generation (heart rate, temperature, etc.)
- Rule-based anomaly detection (emergency or health notification)
- Real-time telemetry streaming to Azure IoT Hub
- Cloud-to-device messages and twin updates support

