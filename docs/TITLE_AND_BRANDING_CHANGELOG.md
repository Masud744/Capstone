# Title and Branding Changelog

> **Official Project Title:**  
> **"Risk-Aware and Explainable AI for Solar-Integrated Residential Energy Management Under Forecast Uncertainty: An IoT-Enabled Framework"**  
>
> **System Identity / Brand Name:** Solar-Aware HEMS / SolarMate  
> **Date:** August 30, 2026

---

## 1. Title Evolution and Hierarchy

During early research and iterative prototyping, several working titles and shorthand names were utilized across different subsystems. This document tracks the unification under the official canonical title.

| Stage | Document / Location | Name Used | Role in Repository |
| :--- | :--- | :--- | :--- |
| **Initial Proposal** | `PROJECT_MASTER_CONTEXT.md` | *A Risk-Aware and Explainable AI Framework for Residential Energy Management Under Forecast Uncertainty* | Historical proposal reference. |
| **Hardware / Firmware Draft** | `firmware/`, `docs/audit/hardware/` | *Solar-Aware HEMS / ESP32 HEMS Firmware v2* | Hardware subsystem short name. |
| **Frontend UI Brand** | `frontend/`, UI navbar, Assistant | *SolarMate / SolarMate AI* | User-facing application product brand. |
| **Official Canonical Title** | All master documentation, `README.md`, `main.py`, paper assets | **"Risk-Aware and Explainable AI for Solar-Integrated Residential Energy Management Under Forecast Uncertainty: An IoT-Enabled Framework"** | Authoritative title for publications, repository, and deployment. |

---

## 2. Updated Metadata & Headers

1. **`frontend/index.html`:**
   - `<title>` updated from *"SolarMate — Solar-Integrated & Risk-Aware Energy Management"* to *"Risk-Aware and Explainable AI for Solar-Integrated Residential Energy Management Under Forecast Uncertainty"*.
   - `<meta name="description">` updated to the canonical title.

2. **`frontend/README.md`:**
   - Subtitle updated to explicitly include the full canonical title while preserving the *"SolarMate"* product branding for the React UI.

3. **`backend/app/main.py`:**
   - FastAPI `title` and `description` verified to contain the exact canonical project title.

4. **Master `README.md` and `docs/`:**
   - All documentation headers unified with the canonical title.
