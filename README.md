AetherSense: Smart Environmental Monitoring System

Overview

AetherSense is an IoT-based environmental monitoring and occupancy detection system designed to support intelligent HVAC-assisted environments. Built around the Raspberry Pi RP2040 microcontroller, the system combines temperature, humidity, light, and sound sensing with machine learning to provide real-time environmental monitoring, occupancy-aware insights, and energy-efficient building management.

The project integrates hardware sensing, cloud-based data processing, machine learning inference, and a web dashboard into a unified end-to-end architecture.

---

 Key Features

* Real-time environmental monitoring
* Multi-modal sensor fusion
* Occupancy-aware analytics
* Cloud-based data logging
* Interactive web dashboard
* Historical trend visualization
* Severity-based alert generation
* Machine learning powered room-state classification
* Scalable and low-cost architecture

---

## Hardware Components

| Component                  |    Purpose                                |
| -------------------------- | -------------------------------------- |
| RP2040 Microcontroller     | Edge processing and sensor integration |
| DHT11 Sensor               | Temperature and humidity monitoring    |
| LM393 Sound Sensor         | Acoustic activity detection            |
| LDR + LM393 Module         | Ambient light monitoring               |
| Breadboard & USB Interface | Connectivity and prototyping           |

---

## System Architecture

### 1. Sensing Layer

Collects environmental data from:

* Temperature
* Humidity
* Light Intensity
* Sound Levels

2. Processing Layer

The RP2040 performs:

* Sensor polling
* Data preprocessing
* Feature vector generation
* Serial communication

### 3. Cloud Layer

Responsible for:

* Data storage
* Machine learning inference
* Historical analytics
* Alert generation

4. Application Layer

A responsive web dashboard provides:

* Live sensor readings
* Time-series graphs
* Alert management
* Room-state predictions

---

## Machine Learning

A Random Forest classifier is used for room-state classification.

### Input Features

* Temperature
* Humidity
* Light Intensity
* Sound Level

### Output Classes

* Safe
* Warning
* Unsafe

### Model Performance

| Metric        | Value  |
| ------------- | ------ |
| Test Accuracy | 99.85% |
| OOB Accuracy  | 99.75% |

The minimal gap between Test and OOB accuracy demonstrates strong model generalization and robustness.

---

## Dashboard Features

* Live environmental metrics
* Historical analytics
* Severity-coded alerts
* Confidence-based predictions
* CSV export support
* Time-series visualizations

---

Project Structure

AetherSense/
├── firmware/
├── dashboard/
├── ml/
├── database/
├── images/
│   ├── hardware_setup.jpg
│   ├── dashboard.png
│   └── architecture.png
├── docs/
│   └── Research_Paper.pdf
├── README.md
└── requirements.txt

 Hardware Setup

System Architecture


Dashboard Preview

Add screenshots of the web dashboard here:


Applications

* Smart Buildings
* HVAC Optimization
* Industrial Safety Monitoring
* Smart Homes
* Occupancy Detection
* Environmental Analytics


Limitations

* DHT11 sampling latency
* Sensitivity to external noise
* Dependence on cloud connectivity
* Requires retraining for significantly different environments


Future Enhancements

* Faster thermal sensing modules
* Wireless communication support
* Edge-based ML inference
* Multi-room deployment
* Occupancy counting
* Predictive HVAC automation

![alt text](image-1.png)

![alt text](image-2.png)

![alt text](image-3.png)

---


Team

* Aditi Akansha
* Vaibhav Singh
* Gowshik R S
* Shashank Pulipati
* H Sharman Singh
