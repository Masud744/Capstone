# ZRF Registration Information

**Registration Portal:** [https://zrf.info/registration](https://zrf.info/registration)  
**Date Created / Updated:** 2026-09-30  
**Project:** Smart Solar-Grid Energy Manager

---

## 📋 Step 1: Personal Information

| Field | Value | Notes / Verification |
| :--- | :--- | :--- |
| **Group Category** | `Group C` | 18 years or above |
| **Full Name** | `Shahriar Alom Masud` | As per NID / Student ID |
| **Email** | `shahriar0002@std.uftb.ac.bd` | Official university email |
| **Mobile Number** | `01740071118` | Active contact number |
| **Current Class / Year** | `4th Year` | Undergraduate |

---

## 🏫 Step 2: Institution Information

| Field | Value | Notes / Verification |
| :--- | :--- | :--- |
| **Institution Name** | `University of Frontier Technology, Bangladesh` | Note spelling: *Frontier* |
| **Institution Address** | `Kaliakair, Gazipur-1750, Bangladesh` | With postal code |
| **District** | `Gazipur` | District |
| **Division** | `Dhaka` | Division |
| **Teacher / Supervisor** | `Farzana Akter` | Faculty Supervisor |
| **Teacher / Mentor Contact** | `farzana0001@uftb.ac.bd` | Official email |

---

## 💡 Step 3: Project Details

### 1. Project Title *
```text
Smart Solar-Grid Energy Manager: An IoT Solution for Intelligent Load Scheduling, Dual-Source Power Sharing, and Bill Reduction
```

---

### 2. Scientific Field * (From Portal Dropdown)
* **Selected Option:** **`Engineering & Innovation`** *(Matches the portal dropdown exactly)*
* *(Alternative if needed: `Robotics & AI`)*

---

### 3. Project Abstract *

```text
As electricity costs rise and rooftop solar adoption grows in Bangladesh, households need better ways to use locally generated solar energy while managing their connection to the national grid. However, many conventional residential solar setups provide limited appliance-level control, making it difficult to dynamically allocate individual loads between available solar power and grid electricity.

To address this challenge, we developed the Smart Solar-Grid Energy Manager, an affordable IoT-based micro-subpanel designed for residential On-Grid, Off-Grid, and Hybrid solar installations. The system uses an intelligent multi-channel relay control architecture to selectively route household appliances according to real-time power availability. For example, lower-power daytime appliances such as lights, fans, and refrigerators can be prioritized for solar energy, while high-power loads such as water pumps or air conditioners can remain on the grid when solar generation is insufficient. A safety-oriented break-before-make switching sequence helps prevent unsafe source overlap and electrical disturbances.

The system further integrates weather-based solar forecasting to support proactive load scheduling, while a web dashboard provides real-time energy monitoring and estimated savings in Bangladeshi Taka (BDT). An integrated AI Assistant provides plain-language energy recommendations, while physical manual switches allow users to retain control during internet or system interruptions. By combining intelligent load allocation, forecasting, safety control, financial monitoring, and human-in-the-loop operation in a low-cost platform, the proposed system aims to improve solar self-consumption, reduce unnecessary grid usage, and provide a practical energy-management solution for residential users in Bangladesh.
```

---

### 4. Project Objectives *

```text
1. Develop an IoT-Based Micro-Subpanel: Design and implement an affordable multi-channel relay controller capable of dynamically allocating individual household loads between available solar power and utility-grid electricity based on real-time energy conditions.

2. Ensure Safe Source Switching: Implement a break-before-make switching sequence and interlocking relay-control logic to eliminate the risk of unsafe source overlap and protect connected loads during source transitions.

3. Implement Weather-Aware Energy Forecasting: Integrate weather and solar-generation forecasting data to support proactive scheduling and energy-aware operation of high-demand household appliances.

4. Provide Real-Time Monitoring and Financial Tracking: Develop an accessible web dashboard for monitoring energy usage and power-source allocation while estimating daily and monthly electricity-cost savings in Bangladeshi Taka (BDT).

5. Support Human-in-the-Loop Operation: Integrate an AI Assistant for plain-language energy recommendations and physical manual switches that allow users to retain direct control when automated or internet-connected operation is unavailable.
```

---

### 5. Innovation / Novelty *

```text
1. Dynamic Appliance-Level Dual-Source Allocation: Unlike conventional whole-home changeover switches or central ATS arrangements that transfer the entire household between power sources, the proposed system dynamically allocates individual appliance circuits between available solar power and utility-grid electricity based on real-time solar capacity.

2. Safety-Conscious Source Transition: Rather than treating source switching as an instantaneous command, the system implements a break-before-make dead-time sequence and software interlocking to eliminate the risk of unintended source overlap and unsafe switching between independent AC sources.

3. Risk-Aware Weather-Based Operation: The system goes beyond simple clock-based timers or static thresholds by incorporating weather forecasts and a defined safety margin when scheduling energy-intensive appliances, reducing the likelihood of relying on insufficient solar generation.

4. Actionable Financial Metrics and Conversational Guidance: The system converts energy-management data into practical household indicators by estimating electricity-cost savings directly in Bangladeshi Taka (BDT) and providing plain-language recommendations through an integrated AI Assistant.

5. Automated Control with Physical Offline Override: The system combines IoT-based automated energy management with physical manual override switches, allowing users to retain direct tactile control of connected loads during internet disruptions, server unavailability, or system restarts.
```

---

### 6. Expected Impact *

```text
1. Household Electricity Cost Optimization: By maximizing the direct utilization of locally generated solar power during peak generation hours, the system reduces reliance on grid electricity, directly lowering monthly utility bills for middle-class households.

2. Efficient Solar Utilization Across Diverse Setups: The system allows households with On-Grid, Off-Grid, or Hybrid solar installations to dynamically channel daytime solar generation to matching loads, reducing wasted solar capacity and easing battery-storage dependency.

3. Electrical Safety and Equipment Protection: By preventing simultaneous source overlap and avoiding harsh power fluctuations during source transitions, the system protects household appliances and domestic wiring while preventing inverter damage.

4. Accessible Energy Awareness for Non-Technical Users: Translating technical electrical data into intuitive metrics such as savings in Bangladeshi Taka (BDT), combined with plain-language recommendations from an AI assistant, empowers homeowners to make informed daily energy decisions.

5. Affordable and Scalable Energy Management: Built on a cost-effective architecture designed for local conditions, the system provides a practical, low-cost pathway for scalable residential solar adoption in developing economies like Bangladesh.
```

---

## 📌 Important Notes for Submission
* **Hardware & Timing Generalization:** As this is a project proposal, specific microcontroller models (e.g., ESP32, ACS712) and fixed delay figures (e.g., 300ms) have been generalized to broad architectural and functional terminology (*multi-channel relay architecture*, *break-before-make safety switching sequence*) to ensure professional standard and flexibility.
* **Compatibility Coverage:** The write-up clearly articulates support across On-Grid, Off-Grid, and Hybrid residential solar systems.
