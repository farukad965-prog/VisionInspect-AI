# VISIONINSPECT AI

## Installation and User Guide

### CAD-Based Intelligent Industrial Visual Inspection System

**Assignment:** VizExperts AI Developer Intern Assignment

**Version:** 1.0

---

## 1. Introduction

VisionInspect AI is a CAD-assisted industrial visual
inspection prototype that analyzes mechanical assembly
images and classifies expected components as present,
missing, or unverifiable.

This guide explains how to install, configure, launch,
and operate the application.

## 2. System Requirements

### Recommended Hardware

- Processor: Intel Core i3 or equivalent and above
- RAM: 8 GB or higher
- Storage: Sufficient space for datasets and dependencies
- Display: 1366 x 768 resolution or higher

### Software Requirements

- Windows 10 or Windows 11
- Python 3
- Git
- Visual Studio Code (optional)
- Modern web browser
- Internet connection for initial installation

These hardware specifications are recommendations,
not experimentally established minimum requirements.

## 3. GitHub Repository

Project source code:

https://github.com/farukad965-prog/VisionInspect-AI

The repository contains the application source code,
sample datasets, inspection outputs, screenshots,
and project documentation.

## 4. Installation Instructions

### Step 1: Clone the Repository

Open PowerShell or a terminal and execute:

```bash
git clone https://github.com/farukad965-prog/VisionInspect-AI.git
```

### Step 2: Open the Project Directory

```bash
cd VisionInspect-AI
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

For Windows Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

If PowerShell activation is blocked, the virtual
environment's Python executable can be used directly.

### Step 5: Install Required Dependencies

```bash
python -m pip install -r requirements.txt
```

Wait until all dependencies are installed.

## 5. Launch the Application

Execute:

```bash
python -m streamlit run app.py
```

The Streamlit dashboard should automatically open
in the default web browser.

If it does not open automatically, visit:

http://localhost:8501

Keep the terminal running while using the application.

## 6. Project Directory Structure

```text
VisionInspect-AI/
|
|-- dataset/
|   |-- sample_01/
|   |-- sample_02/
|
|-- documentation/
|   |-- PROJECT_REPORT.md
|   |-- TESTING_REPORT.md
|   |-- USER_GUIDE.md
|
|-- outputs/
|-- screenshots/
|
|-- src/
|   |-- component_detector.py
|   |-- data_loader.py
|   |-- image_alignment.py
|   |-- inspection_engine.py
|   |-- mask_processor.py
|   |-- visualization.py
|
|-- app.py
|-- requirements.txt
|-- README.md
|-- .gitignore
```

## 7. Dataset Description

Each dataset contains the reference information
required for component inspection.

| File | Description |
|---|---|
| BG_00.png | Real assembly image |
| FG_00.png | CAD reference image |
| Mask_00_00.bmp | Component segmentation mask |
| 0000.json | Component metadata |
| BG_00_TestImage.png | Additional inspection image |
| BG_00_TestImage2.png | Additional inspection image |
| BG_00_TestImage3.png | Additional inspection image |

Additional test images are available in sample_02.

## 8. How to Use the Dashboard

### Step 1: Select Dataset

Open the dataset selection option.

Choose an available dataset:

- sample_01
- sample_02

### Step 2: Select Inspection Image

Choose the assembly image that needs to be inspected.

The available images depend on the selected dataset.

### Step 3: Execute Inspection

Run the inspection using the available dashboard
controls and wait for the results to appear.

The inspection engine processes the image and
corresponding CAD reference information.

### Step 4: View Inspection Summary

The dashboard displays:

- Total components
- Present components
- Missing components
- Unverifiable components

### Step 5: View Annotated Inspection Image

Review the highlighted component regions.

| Color | Meaning |
|---|---|
| Green | Present |
| Red | Missing |
| Yellow | Unverifiable |

### Step 6: View Inspection Analytics

The dashboard provides visual representations
of component inspection results.

These include pie charts and bar charts.

### Step 7: Review Component-Level Report

Inspect individual component records and their
assigned classification.

### Step 8: Filter Inspection Results

Use the available status filter to display
components belonging to a selected category.

### Step 9: Download Inspection Outputs

Use the available download controls to save:

- Complete inspection CSV report
- Filtered inspection CSV report
- Annotated inspection image

## 9. Understanding Inspection Results

### PRESENT

Available visual evidence supports the presence
of the expected component.

### MISSING

Available visual evidence indicates that the
expected component may be absent.

### UNVERIFIABLE

The system does not have sufficient visual
evidence to make a reliable decision.

Unverifiable components should be reviewed manually.

## 10. Sample Inspection Result

Dataset: sample_01

Inspection Image: BG_00.png

| Status | Count |
|---|---:|
| Total Components | 32 |
| Present | 13 |
| Missing | 0 |
| Unverifiable | 19 |

These values represent a recorded prototype result.

They should not be interpreted as independently
validated detection accuracy.

## 11. Application Workflow

```mermaid
flowchart TD
    A[Launch Application] --> B[Select Dataset]
    B --> C[Select Inspection Image]
    C --> D[Execute Inspection]
    D --> E[View Component Summary]
    E --> F[Review Annotated Image]
    F --> G[Analyze Inspection Reports]
    G --> H[Filter Results]
    H --> I[Download Outputs]
```

## 12. Troubleshooting Guide

### Problem 1: Python Command Not Recognized

Possible cause:

Python is not installed or is not available
in the system PATH.

Solution:

Install Python and ensure it is available
from the terminal.

### Problem 2: Module Not Found Error

Solution:

Activate the virtual environment and execute:

```bash
python -m pip install -r requirements.txt
```

### Problem 3: Virtual Environment Activation Error

The application can be launched without activating
the environment manually.

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

### Problem 4: Dashboard Does Not Open

Open the following address manually:

http://localhost:8501

Check the terminal for application errors.

### Problem 5: Port 8501 Already in Use

Execute:

```bash
python -m streamlit run app.py --server.port 8502
```

Then open:

http://localhost:8502

### Problem 6: Dataset Loading Error

Verify that the selected dataset contains
the required images, mask, and JSON metadata.

Do not rename required dataset files without
updating the corresponding application logic.

### Problem 7: Incorrect Component Classification

Possible causes:

- Poor lighting
- Image misalignment
- Small components
- Component occlusion
- Threshold limitations

Review uncertain components manually.

## 13. Stopping the Application

Return to the terminal where Streamlit is running.

Press Ctrl + C.

The application server will stop.

To deactivate the virtual environment:

```bash
deactivate
```

## 14. Important Usage Guidelines

- Use the supplied dataset structure.
- Maintain the original component metadata.
- Use clear assembly images.
- Review uncertain classifications manually.
- Do not interpret inspection counts as accuracy.
- Do not use the prototype as the sole basis
  for safety-critical industrial decisions.

## 15. Current System Scope

The implemented prototype focuses on component
presence and absence assessment.

Component location, orientation, and physical
dimensional verification are described as
proposed future architecture.

These capabilities require further implementation,
camera calibration, and experimental validation.

## 16. Additional Documentation

For technical implementation details:

documentation/PROJECT_REPORT.md

For testing and validation information:

documentation/TESTING_REPORT.md

For the project overview:

README.md

## 17. Conclusion

VisionInspect AI provides an interactive interface
for CAD-assisted industrial component inspection.

Users can select datasets, inspect assembly images,
review component classifications, visualize results,
and download inspection reports.

The prototype demonstrates the potential of
computer vision-assisted industrial inspection,
subject to further calibration and validation.

---

VisionInspect AI | Version 1.0

Installation and User Guide

Developed for the VizExperts AI Developer Intern Assignment.
