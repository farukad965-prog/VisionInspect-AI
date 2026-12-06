# 🔍 VisionInspect AI

### CAD-Based Intelligent Industrial Visual Inspection System

![Python](https://img.shields.io/badge/Python-Programming-blue)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![Version](https://img.shields.io/badge/Version-1.0-orange)

## 📌 Project Overview

VisionInspect AI is a computer vision-based industrial quality inspection system designed to identify present, missing, and unverifiable components in mechanical assemblies using CAD reference data and real-world inspection images.

The system combines image processing, CAD image alignment, component-level analysis, and an interactive Streamlit dashboard to support industrial quality inspection.

## 🎯 Problem Statement

Manual inspection of industrial assemblies can be time-consuming, inconsistent, and prone to human error.

Identifying missing bolts, nuts, washers, covers, and other mechanical components is important for maintaining product quality and assembly reliability.

VisionInspect AI addresses this problem through a computer vision-based inspection workflow.

## 💡 Proposed Solution

The system uses CAD reference images, component masks, JSON metadata, and real-world assembly images to perform component-level inspection.

Each component is classified into one of three categories:

- 🟢 PRESENT: Visual evidence supports component presence.
- 🔴 MISSING: Inspection evidence indicates component absence.
- 🟡 UNVERIFIABLE: Insufficient visual evidence for a reliable decision.

## 🚀 Key Features

- CAD-based visual inspection
- Multiple dataset support
- Image alignment and preprocessing
- Component mask processing
- Component-level inspection
- Edge-based component analysis
- Image change analysis
- Missing component identification
- Color-coded bounding boxes
- Interactive Streamlit dashboard
- Inspection summary cards
- Pie chart and bar chart analytics
- Component search functionality
- Status-based report filtering
- CSV report downloads
- Annotated inspection image downloads

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Input Dataset] --> B[Data Loading]
    B --> C[CAD Image and Mask Processing]
    C --> D[Image Alignment]
    D --> E[Component Region Extraction]
    E --> F[Inspection Engine]
    F --> G[Component Classification]
    G --> H[Present]
    G --> I[Missing]
    G --> J[Unverifiable]
    H --> K[Visualization and Reports]
    I --> K
    J --> K
    K --> L[Streamlit Dashboard]
    L --> M[Download Inspection Results]
```

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OpenCV | Image processing and computer vision |
| NumPy | Numerical and image array operations |
| Pandas | Component reports and data management |
| Streamlit | Interactive web dashboard |
| Plotly | Interactive inspection analytics |
| Scikit-image | Image processing utilities |
| Pillow | Image handling |
| Git and GitHub | Version control and project hosting |

## 📂 Project Structure

```text
VisionInspect-AI/
│
├── dataset/
│   ├── sample_01/
│   └── sample_02/
│
├── outputs/
│   ├── sample_01/
│   └── sample_02/
│
├── src/
│   ├── component_detector.py
│   ├── data_loader.py
│   ├── image_alignment.py
│   ├── inspection_engine.py
│   ├── mask_processor.py
│   └── visualization.py
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Inspection Methodology

### 1. Data Loading

Load the assembly images, CAD reference images, component masks, and JSON metadata from the selected dataset.

### 2. Mask Processing

Process component masks to identify individual component regions.

### 3. Image Alignment

Align CAD reference information with the real-world assembly image to support spatial comparison.

### 4. Component Detection

Extract component regions and evaluate available visual evidence.

### 5. Inspection Engine

Analyze edge scores and image change scores to support component classification.

### 6. Visualization

Generate annotated inspection images using color-coded component bounding boxes.

### 7. Report Generation

Generate component-level inspection reports and display the results through an interactive dashboard.

## 📦 Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/farukad965-prog/VisionInspect-AI.git
cd VisionInspect-AI
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 3: Activate the Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source .venv/bin/activate
```

### Step 4: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Run the Application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal, usually:

```text
http://localhost:8501
```

## 🖥️ Dashboard Features

### Inspection Overview

Displays the total number of components and their inspection status.

### Visual Inspection

Displays the original assembly image alongside the annotated inspection result.

### Inspection Analytics

Provides interactive pie charts and bar charts for component status analysis.

### Component Inspection Report

Displays component IDs, component names, edge scores, change scores, and inspection status.

### Download Inspection Results

Allows users to download:

- Full inspection report
- Filtered inspection report
- Annotated inspection image

## 📊 Sample Inspection Results

Dataset: sample_01

Inspection Image: BG_00.png

| Inspection Status | Component Count | Percentage |
|---|---:|---:|
| Present | 13 | 40.63% |
| Missing | 0 | 0.00% |
| Unverifiable | 19 | 59.38% |
| Total | 32 | 100% |

These values represent the observed inspection output for the selected sample image. They are not independently validated accuracy measurements.

## 🖼️ Sample Inspection Output

![Annotated Inspection Result](outputs/sample_01/BG_00_annotated.png)

The annotated image highlights component inspection regions using color-coded bounding boxes.

## 🏭 Potential Industrial Applications

- Manufacturing quality control
- Mechanical assembly verification
- Automotive component inspection
- Industrial equipment inspection
- Missing fastener detection
- Production line quality monitoring
- CAD-based assembly validation

## ⚠️ Current Limitations

- Inspection performance depends on image quality.
- Lighting variations can affect visual analysis.
- Occluded or hidden components may remain unverifiable.
- Accurate CAD-to-image alignment is important.
- Small components may require higher-resolution images.
- Threshold-based classification may require calibration for different assemblies.
- Further validation is required before production deployment.

## 🔮 Future Improvements

- Deep learning-based component detection
- Improved automatic image alignment
- Real-time camera integration
- Multi-angle component inspection
- Adaptive inspection thresholds
- Automated PDF report generation
- Inspection history and database integration
- Industrial production line integration

## 📝 Conclusion

VisionInspect AI demonstrates a CAD-assisted approach to industrial visual quality inspection.

By combining computer vision, component-level analysis, interactive visualization, and downloadable reports, the project provides a prototype for supporting mechanical assembly verification.

The system can be extended through improved detection algorithms, larger datasets, and further industrial validation.

---

**VisionInspect AI | CAD-Based Visual Quality Inspection | Version 1.0**
