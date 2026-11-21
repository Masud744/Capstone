# Project Technical Overview

### **Project Title**
**Risk-Aware and Explainable AI for Solar-Integrated Residential Energy Management Under Forecast Uncertainty: An IoT-Enabled Framework**

* **Institution:** Department of Internet of Things and Robotics Engineering, University of Frontier Technology, Bangladesh (UFTB)
* **Project Team:** Shahriar Alom Masud, Mehedi Hasan Shohid
* **Supervisor:** Farzana Akter

---

### **1. Executive Summary**
This project presents an end-to-end cyber-physical Home Energy Management System (HEMS) designed to optimize residential solar self-consumption and minimize grid electricity costs. Unlike traditional systems that blindly trust deterministic point forecasts, this framework explicitly accounts for meteorological and load forecast uncertainty. It integrates machine learning forecasts with Explainable AI (XAI), a secured advisory Large Language Model (LLM), and a dual-source embedded hardware switching testbed to ensure safe, cost-effective, and transparent residential load scheduling.

---

### **2. Core Problem Addressed**
* **Forecast Uncertainty & Peak Grid Spikes:** Solar generation is intermittent due to passing cloud cover, and household demand varies dynamically. Blindly scheduling heavy appliances based on single-point predictions often leads to unexpected drops in solar output, forcing costly, unplanned power draws from the utility grid.
* **Lack of Transparency & Safety:** Most automated controllers act as black boxes without explaining their reasoning to occupants, and standard switching circuits risk destructive short circuits (cross-conduction) when switching between asynchronous AC sources.

---

### **3. Key Technical Modules & Architecture**

#### **A. Uncertainty-Aware Forecasting & Solar Surplus Optimization**
* **Leakage-Free Predictive Models:** Machine learning models forecast 24-hour day-ahead photovoltaic (PV) generation and household electrical load demand using meteorological and historical consumption features.
* **Safe Solar Surplus Estimation:** The system dynamically computes available safe solar headroom by subtracting a risk margin ($k \cdot \sigma$) from point predictions, prioritizing appliances that can run purely on clean solar power without grid penalties.

#### **B. Dual-Layer Explainability & Advisory LLM (SolarMate AI)**
* **Axiomatic Attribution (TreeSHAP):** Provides local feature attributions and global rankings to explain the exact mathematical drivers behind each scheduling decision.
* **Air-Gapped Conversational Assistant (SolarMate AI):** Integrates an LLM with read-only tool-calling capabilities to translate complex model decisions and live telemetry into plain-language advice for homeowners.
* **Architectural Safety Boundary:** The conversational agent is strictly air-gapped from hardware actuation; natural language outputs cannot directly switch relays or bypass deterministic safety rules.

#### **C. Dual-Source Concurrent Routing & Hardware Safety**
* **Independent Appliance-Level Routing:** An 8-channel relay matrix enables selective routing where independent appliances can run simultaneously from different sources (e.g., critical or lighter loads on solar, while heavier loads remain on the utility grid).
* **Break-Before-Make (BBM) Interlock:** Implements a strict software/hardware dead-time interlock ($300\text{ ms}$) during transfer switching to eliminate cross-conduction and phase-to-phase short circuits between the solar inverter and utility grid.

#### **D. Embedded Edge Metrology (ESP32 & FreeRTOS)**
* **Dual-Core Concurrency:** Deployed on an ESP32 microcontroller running FreeRTOS. Core 1 is strictly dedicated to continuous high-speed True RMS voltage and current sampling (using ZMPT101B and ACS712 sensors), while Core 0 handles network communication, cloud synchronization, and HTTP telemetry.

#### **E. Cyber-Physical Security & Provisioning**
* **SmartProv Wi-Fi Provisioning:** Eliminates hardcoded Wi-Fi credentials in firmware using *SmartProv*, a custom captive-portal library that allows secure on-site network configuration and persists encrypted credentials into ESP32 Non-Volatile Storage (NVS).
* **Enterprise Access Control:** Full-stack web dashboard supported by Supabase PostgreSQL featuring Role-Based Access Control (RBAC) and an Admin Approval Matrix, preventing unauthorized users from accessing live telemetry or issuing control commands.

---

### **4. Practical Impact**
* **Economic & Grid Benefit:** Maximizes clean solar self-consumption and mitigates peak grid draw without risking sudden overload.
* **User Trust:** Bridges the gap between complex AI decisions and consumer trust through plain-language explanations.
* **System Reliability:** Combines electrical fail-safes (BBM switching) and cyber safeguards (RBAC, air-gapped LLM, no hardcoded secrets) for dependable long-term residential deployment.
