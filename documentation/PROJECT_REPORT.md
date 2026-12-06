# VISIONINSPECT AI

## CAD-Based Intelligent Industrial Visual Inspection System

### AI Developer Intern Assignment — VizExperts

---

## 1. Executive Summary

VisionInspect AI is a computer vision-based industrial inspection prototype designed to identify present, missing, and unverifiable mechanical components by comparing real-world assembly images with CAD reference information.

The system integrates image preprocessing, CAD mask processing, image alignment, component region extraction, edge-based analysis, image change analysis, and an interactive Streamlit dashboard.

The project also proposes a high-level architecture for future component location and dimensional verification.

## 2. Project Objectives

- Identify mechanical components using CAD reference data.
- Determine whether components are present or missing.
- Highlight inspected component regions.
- Identify components with insufficient visual evidence.
- Generate detailed component-level inspection reports.
- Provide an interactive inspection dashboard.
- Propose an architecture for location and dimensional verification.

## 3. Assignment Problem Statement 1

### Component Presence and Absence Detection

The objective is to determine whether the components listed in the supplied JSON metadata are available in the real-world assembly image.

The assignment requires:

1. Highlighting present components in real and CAD images.
2. Highlighting absent components in real images.
3. Identifying individual components using their names and pixel identifiers.

### Proposed Implementation

VisionInspect AI uses CAD component masks and JSON metadata to extract expected component regions.

The inspection engine evaluates visual evidence within these regions using edge analysis and, where applicable, reference image comparison.

Components are classified into:

- PRESENT: Visual evidence supports component presence.
- MISSING: Visual evidence indicates possible component absence.
- UNVERIFIABLE: Available evidence is insufficient for a reliable decision.

The third category prevents uncertain components from being automatically classified as present or missing.

## 4. Dataset Description

The supplied dataset contains reference information and real-world assembly images.

| Data Type | Purpose |
|---|---|
| Real Image | Physical assembly inspection |
| CAD Image | Expected assembly representation |
| Component Mask | Component region identification |
| JSON Metadata | Component names and pixel identifiers |
| Test Images | Evaluation of different assembly conditions |

The dataset includes mechanical components such as:

- Bolts
- Nuts
- Washers
- Side covers
- Mechanical enclosure components

## 5. Technology Stack

| Technology | Application |
|---|---|
| Python | Core implementation |
| OpenCV | Computer vision and image processing |
| NumPy | Numerical operations |
| Pandas | Inspection report management |
| Streamlit | Interactive dashboard |
| Plotly | Inspection analytics |
| Pillow | Image handling |
| GitHub | Source code management |

## 6. Implemented System Architecture

```mermaid
flowchart TD
    A[Input Dataset] --> B[Data Loading]
    B --> C[CAD Mask and JSON Processing]
    C --> D[Image Alignment]
    D --> E[Component Region Extraction]
    E --> F[Image Preprocessing]
    F --> G[Edge and Change Analysis]
    G --> H[Component Classification]
    H --> I[Present]
    H --> J[Missing]
    H --> K[Unverifiable]
    I --> L[Visualization]
    J --> L
    K --> L
    L --> M[Inspection Reports]
    M --> N[Streamlit Dashboard]
```

## 7. Implementation Methodology

### 7.1 Data Loading

The system loads assembly images, CAD reference images, masks, and component metadata.

### 7.2 Component Mask Processing

Stencil values from JSON metadata are associated with corresponding pixel regions in the component mask.

### 7.3 Image Alignment

CAD reference information is aligned with the real-world image to support component-level spatial comparison.

### 7.4 Image Preprocessing

The inspection engine applies:

- Grayscale conversion
- Gaussian smoothing
- Canny edge detection
- Distance transform

These operations support visual comparison between expected component boundaries and observed image features.

### 7.5 Component Region Extraction

Expected component regions are extracted using mask pixel values, bounding boxes, and component metadata.

### 7.6 Edge-Based Inspection

The inspection engine evaluates the proportion of expected component boundary pixels located near detected image edges.

A higher edge score indicates stronger boundary agreement.

### 7.7 Reference Image Change Analysis

Where a suitable reference image is available, the system calculates normalized intensity differences between corresponding component regions.

The change score is combined with edge evidence to support component classification.

### 7.8 Component Classification

The system applies threshold-based decision rules to classify components.

Small, occluded, or visually ambiguous regions may remain unverifiable.

### 7.9 Visual Defect Highlighting

The inspection output uses color-coded bounding boxes:

| Color | Inspection Status |
|---|---|
| Green | Present |
| Red | Missing |
| Yellow | Unverifiable |

Bounding boxes represent expected component regions in the inspected image.

## 8. Interactive Dashboard

The Streamlit dashboard provides:

- Dataset selection
- Inspection image selection
- Total component count
- Present component count
- Missing component count
- Unverifiable component count
- Original image visualization
- Annotated inspection visualization
- Inspection analytics
- Component-level reports
- Status filtering
- Downloadable inspection results

## 9. Sample Inspection Results

Dataset: sample_01

Image: BG_00.png

| Status | Component Count |
|---|---:|
| Total Components | 32 |
| Present | 13 |
| Missing | 0 |
| Unverifiable | 19 |

These results represent the observed prototype output for the selected sample.

They do not represent independently validated detection accuracy.

The high number of unverifiable components indicates that further alignment, threshold calibration, and detection improvements are required.

## 10. Assignment Problem Statement 2

### Proposed Component Location and Dimensional Verification Architecture

The second problem statement requires a high-level architecture to determine whether components are positioned correctly and whether their dimensions match the CAD reference.

The following architecture is proposed for future implementation.

### 10.1 Proposed System Architecture

```mermaid
flowchart TD
    A[CAD Model and Component Metadata] --> C[Expected Geometry Extraction]
    B[Real Image Acquisition] --> D[Camera Calibration]
    D --> E[Lens Distortion Correction]
    C --> F[CAD-to-Image Registration]
    E --> F
    F --> G[Component Detection and Segmentation]
    G --> H[Presence Verification]
    G --> I[Location Verification]
    G --> J[Dimensional Verification]
    H --> K[Tolerance Evaluation]
    I --> K
    J --> K
    K --> L[Pass Fail or Review Decision]
    L --> M[Inspection Dashboard]
    M --> N[Quality Inspection Report]
```

### 10.2 Camera Calibration

Camera calibration estimates intrinsic camera parameters and lens distortion.

A calibrated reference or known physical scale is required for meaningful dimensional measurements.

### 10.3 CAD Geometry Extraction

Expected component information is extracted from the CAD model:

- Component center coordinates
- Expected dimensions
- Component orientation
- Expected boundaries
- Engineering tolerances

### 10.4 CAD-to-Image Registration

Feature matching and geometric transformation techniques can be used to align CAD information with the captured image.

For non-planar assemblies, camera pose estimation or 3D registration may be required.

### 10.5 Component Detection

Future implementations may use object detection or instance segmentation models to identify actual component boundaries and locations.

Possible approaches include:

- YOLO-based object detection
- Mask R-CNN
- Feature-based matching
- Contour-based segmentation

### 10.6 Location Verification

The detected component center is compared with its expected center after registration.

Position error:

Position Error = sqrt((Xactual - Xexpected)^2 + (Yactual - Yexpected)^2)

If the measured position error exceeds the engineering tolerance, the component is flagged for review.

### 10.7 Dimensional Verification

The measured component dimensions are compared with expected CAD dimensions.

Dimension Error (%) = Absolute(Measured - Expected) / Expected x 100

For reliable physical measurements, the system requires calibrated imaging, known scale, and appropriate perspective correction.

For complex 3D assemblies, depth cameras, stereo vision, or multi-view reconstruction may be required.

### 10.8 Orientation Verification

The detected component orientation can be compared with its expected CAD orientation.

Angular deviations exceeding the permitted tolerance are flagged.

### 10.9 Decision Engine

| Inspection Condition | Proposed Result |
|---|---|
| Component absent | Missing |
| Position outside tolerance | Misaligned |
| Dimensions outside tolerance | Dimensional defect |
| Orientation outside tolerance | Orientation defect |
| All checks within tolerance | Pass |
| Insufficient measurement evidence | Manual review |

### 10.10 Expected Benefits

- Automated assembly verification
- Detection of misplaced components
- Identification of dimensional deviations
- Improved inspection consistency
- Reduced manual inspection effort
- Better manufacturing quality control

Problem Statement 2 is a proposed architecture and is not claimed as an implemented dimensional measurement system.

## 11. Current Limitations

- Detection depends on image quality.
- Lighting variations may affect inspection scores.
- Occluded components may remain unverifiable.
- Small components may require higher-resolution images.
- Incorrect alignment may cause classification errors.
- Thresholds require further calibration.
- Ground-truth validation is required to measure detection accuracy.
- Physical dimensional verification requires calibrated measurement data.

## 12. Future Enhancements

- Deep learning-based component segmentation
- Improved automatic image registration
- Camera calibration integration
- Component location verification
- Dimensional tolerance analysis
- Multi-angle assembly inspection
- Real-time camera integration
- Automated PDF report generation
- Inspection history management

## 13. Industrial Applications

- Manufacturing quality assurance
- Mechanical assembly inspection
- Automotive assembly verification
- Industrial equipment inspection
- Missing fastener identification
- Production line quality monitoring

## 14. Conclusion

VisionInspect AI demonstrates a CAD-assisted computer vision approach to industrial component inspection.

The implemented prototype combines component masks, image processing, visual evidence analysis, and an interactive dashboard to support component presence and absence assessment.

The proposed architecture extends this approach toward component location, orientation, and dimensional verification.

Further calibration and validation are necessary before deployment in a production environment.

---

VisionInspect AI | Version 1.0

Developed for the VizExperts AI Developer Intern Assignment.
