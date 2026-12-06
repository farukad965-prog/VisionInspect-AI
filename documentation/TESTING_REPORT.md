# VISIONINSPECT AI

## Final Software Testing and Validation Report

### CAD-Based Intelligent Industrial Visual Inspection System

**Assignment:** VizExperts AI Developer Intern Assignment

**Project Version:** 1.0

**Testing Status:** Functional testing completed

---

## 1. Executive Summary

VisionInspect AI is a CAD-assisted industrial visual
inspection prototype designed to evaluate mechanical
component presence and absence.

Final application testing was conducted using five
inspection images across two supplied datasets.

The system generated 160 component-level evaluations
and passed all five component count consistency checks.

All 15 final functional and submission-readiness checks
were confirmed by the project developer.

Independent detection accuracy validation remains
outside the completed testing scope.

## 2. Testing Objectives

- Verify application startup and execution.
- Validate dataset and inspection image selection.
- Evaluate component-level classification.
- Verify component names and pixel identifiers.
- Validate CAD and real image highlighting.
- Verify dashboard analytics and filtering.
- Validate downloadable inspection outputs.
- Confirm component count consistency.
- Identify current system limitations.

## 3. Testing Environment

| Parameter | Configuration |
|---|---|
| Operating System | Windows 11 |
| Programming Language | Python |
| Development Environment | Visual Studio Code |
| User Interface | Streamlit |
| Computer Vision | OpenCV |
| Numerical Processing | NumPy |
| Data Management | Pandas |
| Visualization | Plotly |
| Version Control | Git and GitHub |

## 4. Testing Methodology

The final testing process included:

1. Application startup.
2. Dataset selection.
3. Inspection image selection.
4. Component inspection execution.
5. Component classification analysis.
6. Visual highlighting verification.
7. Dashboard functionality verification.
8. Report download verification.
9. Component count consistency validation.
10. GitHub accessibility verification.

## 5. Final Dataset Testing Results

| Test ID | Dataset | Inspection Image | Execution Status |
|---|---|---|---|
| TC-01 | sample_01 | BG_00.png | Pass |
| TC-02 | sample_02 | BG_00.png | Pass |
| TC-03 | sample_02 | BG_00_TestImage.png | Pass |
| TC-04 | sample_02 | BG_00_TestImage2.png | Pass |
| TC-05 | sample_02 | BG_00_TestImage3.png | Pass |

All five inspection images generated classification
results successfully.

Pass indicates successful execution and output
consistency, not independently verified classification
accuracy.

## 6. Final Component Inspection Results

| Test ID | Total | Present | Missing | Unverifiable |
|---|---:|---:|---:|---:|
| TC-01 | 32 | 13 | 0 | 19 |
| TC-02 | 32 | 6 | 0 | 26 |
| TC-03 | 32 | 5 | 3 | 24 |
| TC-04 | 32 | 5 | 0 | 27 |
| TC-05 | 32 | 8 | 0 | 24 |
| Total | 160 | 37 | 3 | 120 |

These results represent actual recorded application
outputs provided by the project developer.

## 7. Aggregate Inspection Statistics

| Classification | Count | Percentage |
|---|---:|---:|
| Present | 37 | 23.125% |
| Missing | 3 | 1.875% |
| Unverifiable | 120 | 75.000% |
| Total | 160 | 100.000% |

The total represents component evaluations across
five images, not necessarily unique physical components.

## 8. Overall Inspection Distribution

```mermaid
pie showData
    title Overall Component Inspection Results
    "Present" : 37
    "Missing" : 3
    "Unverifiable" : 120
```

## 9. Comparative Test Case Analysis

| Test ID | Present Rate | Missing Rate | Unverifiable Rate |
|---|---:|---:|---:|
| TC-01 | 40.625% | 0.000% | 59.375% |
| TC-02 | 18.750% | 0.000% | 81.250% |
| TC-03 | 15.625% | 9.375% | 75.000% |
| TC-04 | 15.625% | 0.000% | 84.375% |
| TC-05 | 25.000% | 0.000% | 75.000% |

### Key Observations

- All five images were processed successfully.
- TC-01 produced the highest present component count.
- TC-03 classified three components as missing.
- TC-04 produced the highest unverifiable count.
- The overall unverifiable rate was 75%.
- Further calibration is required to improve
  classification coverage.

## 10. Component Count Consistency Validation

Validation equation:

Total Components = Present + Missing + Unverifiable

| Test ID | Validation | Result |
|---|---|---|
| TC-01 | 32 = 13 + 0 + 19 | Pass |
| TC-02 | 32 = 6 + 0 + 26 | Pass |
| TC-03 | 32 = 5 + 3 + 24 | Pass |
| TC-04 | 32 = 5 + 0 + 27 | Pass |
| TC-05 | 32 = 8 + 0 + 24 | Pass |
| Overall | 160 = 37 + 3 + 120 | Pass |

Component count consistency: 100%

Passed count validation tests: 5 out of 5

This metric represents output consistency and must
not be interpreted as detection accuracy.

## 11. Final Functional Testing Results

| Test ID | Functionality | Result |
|---|---|---|
| FT-01 | Application launches without errors | Pass |
| FT-02 | All five inspection images work | Pass |
| FT-03 | Component names and pixel identifiers displayed | Pass |
| FT-04 | Present components highlighted on real images | Pass |
| FT-05 | Present components highlighted on CAD images | Pass |
| FT-06 | Missing components highlighted on real images | Pass |
| FT-07 | Unverifiable components identified | Pass |
| FT-08 | Pie chart visualization | Pass |
| FT-09 | Bar chart visualization | Pass |
| FT-10 | Component status filtering | Pass |
| FT-11 | Full CSV report download | Pass |
| FT-12 | Filtered CSV report download | Pass |
| FT-13 | Annotated image download | Pass |
| FT-14 | Public GitHub accessibility | Pass |
| FT-15 | Dataset sharing permission | Confirmed |

All 15 functional and submission-readiness checks
were confirmed by the project developer.

These results are based on developer testing and
have not been independently audited.

## 12. Visual Inspection Validation

The application uses color-coded component annotations.

| Color | Classification |
|---|---|
| Green | Present |
| Red | Missing |
| Yellow | Unverifiable |

The following visualization features were confirmed:

- Present component highlighting on real images.
- Present component highlighting on CAD images.
- Missing component highlighting on real images.
- Identification of unverifiable components.
- Display of component names and pixel identifiers.

## 13. Dashboard and Report Validation

The following features were tested successfully:

- Dataset selection.
- Inspection image selection.
- Component count summaries.
- Pie chart visualization.
- Bar chart visualization.
- Component status filtering.
- Complete CSV report download.
- Filtered CSV report download.
- Annotated image download.

## 14. Assignment Requirement Validation

### Problem Statement 1

| Requirement | Implementation Status |
|---|---|
| Component presence assessment | Implemented |
| Component absence assessment | Implemented |
| Present component highlighting on real images | Confirmed |
| Present component highlighting on CAD images | Confirmed |
| Missing component highlighting on real images | Confirmed |
| Component name identification | Confirmed |
| Pixel identifier display | Confirmed |
| Inspection result visualization | Confirmed |

### Problem Statement 2

A high-level architecture has been documented for:

- Component location verification.
- Component orientation verification.
- Dimensional verification.
- Camera calibration.
- Engineering tolerance evaluation.
- Automated quality inspection decisions.

Problem Statement 2 is a proposed architecture.

Physical dimensional verification has not been
implemented or experimentally validated.

## 15. Accuracy and Performance Evaluation

The current testing establishes successful application
execution and component count consistency.

The system assigned present or missing classifications
to 40 out of 160 component evaluations.

Classification coverage:

40 / 160 x 100 = 25%

Unverifiable rate:

120 / 160 x 100 = 75%

Classification coverage measures the proportion of
evaluations receiving a present or missing decision.

It does not measure whether those decisions are correct.

Independent accuracy evaluation requires manually
verified ground-truth component labels.

Recommended future evaluation metrics include:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion matrix
- Classification coverage
- Inspection execution time

No unsupported accuracy or execution time claims
are made in this report.

## 16. Current Limitations

- The overall unverifiable rate is 75%.
- Ground-truth classification accuracy is unverified.
- Small components may be difficult to inspect.
- Lighting variations may affect visual evidence.
- Occlusion may reduce classification reliability.
- CAD-to-image alignment may influence results.
- Classification thresholds require further calibration.
- Physical dimensional verification is not implemented.
- Production-level reliability has not been established.

## 17. Recommended Future Improvements

- Improve automatic CAD-to-image registration.
- Optimize component classification thresholds.
- Improve small component detection.
- Introduce deep learning-based segmentation.
- Expand manually labeled evaluation datasets.
- Evaluate different lighting and camera conditions.
- Integrate camera calibration.
- Implement component location verification.
- Implement dimensional tolerance analysis.
- Benchmark inspection execution time.

## 18. GitHub Repository Validation

Repository:

https://github.com/farukad965-prog/VisionInspect-AI

The following checks were confirmed:

- Source code availability.
- README documentation availability.
- Dashboard screenshot availability.
- Project report availability.
- Testing report availability.
- Installation and user guide availability.
- Public repository accessibility.
- Permission to publicly share assignment data.

## 19. Final Testing Summary

| Evaluation Metric | Result |
|---|---|
| Inspection images tested | 5 |
| Successful dataset executions | 5/5 |
| Functional and readiness checks confirmed | 15/15 |
| Total component evaluations | 160 |
| Present classifications | 37 |
| Missing classifications | 3 |
| Unverifiable classifications | 120 |
| Component count consistency | 100% |
| Classification coverage | 25% |
| Unverifiable rate | 75% |
| Independent detection accuracy | Not established |
| Dimensional verification | Proposed architecture |

## 20. Conclusion

VisionInspect AI successfully demonstrates a functional
CAD-assisted industrial visual inspection prototype.

All five inspection images generated results and
passed component count consistency validation.

The confirmed functional checks demonstrate the
availability of the intended dashboard, visualization,
classification, and reporting capabilities.

The high unverifiable rate highlights the need for
further image registration improvements, threshold
calibration, and ground-truth validation.

The project also provides a proposed architecture
for future component location, orientation, and
dimensional verification.

Further development and experimental validation are
required before production or safety-critical use.

---

VisionInspect AI | Version 1.0

Final Software Testing and Validation Report

Developed for the VizExperts AI Developer Intern Assignment.
