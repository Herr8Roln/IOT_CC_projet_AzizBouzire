# IoT Virtual Sensor Project – ThingsBoard + MQTT + Python

## 📌 Introduction
This project demonstrates a complete IoT workflow using ThingsBoard as the IoT platform and a Python script acting as a virtual sensor. The sensor sends telemetry data using MQTT, visualizes information on a dashboard, and receives downlink commands from the platform through shared attributes.

---

## 🏗️ Architecture Diagram
![Architecture Diagram](architecture-diagram.png)

*(Add your generated diagram as `architecture-diagram.png` in the repository)*

---

## 🧪 Steps to Reproduce

### 1. Create a ThingsBoard Account
Use the cloud platform:  
https://demo.thingsboard.io  
Create a Tenant Administrator account.

---

### 2. Create a Device
1. Go to **Devices**  
2. Click **+ Add Device**  
3. Name: `VirtualSensor01`  
4. Device type: `default`  
5. Save  
6. Open the device → **Credentials**  
7. Copy the **Access Token**

---

### 3. Install Python Requirements
Run the following command:

```bash
pip install paho-mqtt
