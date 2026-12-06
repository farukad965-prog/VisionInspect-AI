# VISIONINSPECT AI

## Software Testing and Validation Report

### VizExperts — AI Developer Intern Assignment

**Project Version:** 1.0

---

## 1. Introduction

This document describes the testing and validation process
for VisionInspect AI, a CAD-based intelligent industrial
visual inspection system.

The purpose of testing is to evaluate application
functionality, component inspection, visualization,
report generation, and system reliability.

## 2. Testing Objectives

- Verify successful application execution.
- Validate dataset loading.
- Verify CAD mask and JSON metadata processing.
- Evaluate component classification.
- Verify image alignment and visualization.
- Validate dashboard functionality.
- Verify downloadable inspection reports.
- Identify system limitations.

## 3. Testing Environment

| Parameter | Configuration |
|---|---|
| Operating System | Windows 11 |
| Programming Language | Python |
| Development Environment | Visual Studio Code |
| User Interface | Streamlit |
| Computer Vision Library | OpenCV |
| Numerical Processing | NumPy |
| Data Management | Pandas |
| Visualization | Plotly |
| Version Control | Git and GitHub |

## 4. Testing Methodology

The testing process includes:

1. Application startup testing.
2. Dataset loading testing.
3. Component inspection testing.
4. Image visualization testing.
5. Dashboard functionality testing.
6. Report generation testing.
7. Output consistency validation.
8. Repository verification.

## 5. Dataset Test Cases

| Test ID | Dataset | Inspection Image | Status |
|---|---|---|---|
| TC-01 | sample_01 | BG_00.png | Output recorded |
| TC-02 | sample_02 | BG_00.png | Pending confirmation |
| TC-03 | sample_02 | BG_00_TestImage.png | Pending confirmation |
| TC-04 | sample_02 | BG_00_TestImage2.png | Pending confirmation |
| TC-05 | sample_02 | BG_00_TestImage3.png | Pending confirmation |

Test statuses should be updated after confirming
the actual execution results.

## 6. Functional Testing

| Test ID | Functionality | Expected Result | Status |
|---|---|---|---|
| FT-01 | Application startup | Dashboard opens | Pending confirmation |
| FT-02 | Dataset selection | Dataset loads correctly | Pending confirmation |
| FT-03 | Image selection | Selected image loads | Pending confirmation |
| FT-04 | JSON processing | Component metadata loads | Pending confirmation |
| FT-05 | Mask processing | Component regions extracted | Pending confirmation |
| FT-06 | Image alignment | Aligned reference generated | Pending confirmation |
| FT-07 | Inspection execution | Component results generated | Pending confirmation |
| FT-08 | Component classification | Inspection status assigned | Pending confirmation |
| FT-09 | Image annotation | Bounding boxes displayed | Pending confirmation |
| FT-10 | Dashboard metrics | Component counts displayed | Pending confirmation |
| FT-11 | Pie chart | Status distribution displayed | Pending confirmation |
| FT-12 | Bar chart | Component statistics displayed | Pending confirmation |
| FT-13 | Component filtering | Selected status displayed | Pending confirmation |
| FT-14 | CSV download | Inspection report downloaded | Pending confirmation |
| FT-15 | Image download | Annotated image downloaded | Pending confirmation |
| FT-16 | GitHub synchronization | Repository up to date | Pass |

## 7. Recorded Sample Inspection Result

**Dataset:** sample_01

**Inspection Image:** BG_00.png

| Inspection Status | Count | Percentage |
|---|---:|---:|
| Present | 13 | 40.63% |
| Missing | 0 | 0.00% |
| Unverifiable | 19 | 59.38% |
| Total | 32 | 100% |

Individual percentages are rounded independently.

## 8. Component Status Distribution

```mermaid
pie showData
    title Sample Inspection Result
    "Present" : 13
    "Missing" : 0
    "Unverifiable" : 19
```

## 9. Output Consistency Validation

The following equation is used to verify the
consistency of component inspection results:

Total Components = Present + Missing + Unverifiable

For the recorded sample:

32 = 13 + 0 + 19

Result: PASS

The recorded component counts are internally consistent.

This does not establish component detection accuracy.

## 10. Inspection Classification

### PRESENT

Visual evidence supports the presence of the
expected mechanical component.

### MISSING

Visual evidence indicates possible absence of
the expected mechanical component.

### UNVERIFIABLE

Available visual evidence is insufficient for
a reliable classification.

The unverifiable category helps avoid unsupported
inspection decisions.

## 11. Visual Inspection Validation

The system uses color-coded inspection annotations.

| Color | Classification |
|---|---|
| Green | Present |
| Red | Missing |
| Yellow | Unverifiable |

Visual validation should confirm that bounding boxes
correspond to the expected component regions.

The assignment requirement for highlighting present
components on both real and CAD images must also
be checked.

## 12. Report Generation Validation

The application provides inspection outputs including:

- Component-level inspection reports.
- CSV inspection reports.
- Filtered inspection reports.
- Annotated inspection images.
- Component status summaries.

Each downloaded output should be opened and
checked for completeness and correctness.

## 13. Edge Case Testing

| Test Scenario | Expected Behavior |
|---|---|
| Small components | Avoid unsupported classification |
| Occluded components | Mark uncertain results as unverifiable |
| Lighting variations | Evaluate available visual evidence |
| Missing components | Identify possible absence |
| Image misalignment | Identify unreliable inspection regions |
| Invalid dataset | Handle input errors appropriately |
| Missing input files | Display an appropriate error |

These are proposed validation scenarios.
Their execution results require confirmation.

## 14. Accuracy and Performance Evaluation

The recorded sample provides component classification
counts, not independently validated accuracy.

Formal accuracy evaluation requires manually verified
ground-truth labels.

Recommended evaluation metrics include:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion matrix
- Unverifiable component rate
- Inspection execution time

No unsupported accuracy or performance claims
are made in this report.

## 15. Current Testing Limitations

- Limited recorded sample results.
- Ground-truth labels have not been independently verified.
- Lighting variations may affect inspection.
- Small components may be difficult to classify.
- Image alignment may influence inspection results.
- Threshold calibration requires further evaluation.
- Physical dimensional verification is not implemented.

## 16. Future Testing Improvements

- Expand the manually labeled evaluation dataset.
- Test multiple lighting conditions.
- Evaluate different camera angles.
- Measure component-level detection accuracy.
- Benchmark inspection execution time.
- Improve classification thresholds.
- Validate location and dimensional verification
  after implementation.

## 17. GitHub Repository Verification

The project repository has been verified for
source code availability and synchronization.

Recorded Git status:

On branch main

Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean

Repository:

https://github.com/farukad965-prog/VisionInspect-AI

## 18. Conclusion

VisionInspect AI demonstrates a functional approach
to CAD-assisted industrial visual inspection.

The recorded sample inspection result satisfies
component count consistency.

Additional functional testing, ground-truth validation,
and threshold calibration are required to establish
reliable detection performance.

The proposed location and dimensional verification
architecture remains a future implementation.

---

VisionInspect AI | Version 1.0

Software Testing and Validation Report
