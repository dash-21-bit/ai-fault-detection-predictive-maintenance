# Project Report — AI Fault Detection & Predictive Monitoring

## 1) Objective
Build an ML-based anomaly detector for industrial sensor signals (temp/pressure/vibration) to flag potential faults for predictive monitoring.

## 2) Tools / Apps Used
- Python (pandas, numpy, scikit-learn)
- Git/GitHub
- (Pro) feature engineering, tests, CI, Docker

## 3) Dataset
Synthetic plant dataset generated to reflect normal operating conditions with injected fault windows.

## 4) Method
- Train IsolationForest on sensor features
- Evaluate predicted anomalies vs injected fault label
- Discuss deployment constraints (edge compute, false positives)

## 5) Testing & Evaluation
- Confusion matrix + classification report
- (Pro) unit tests for feature engineering functions

## 6) Results
Baseline detector flags abnormal windows. Results depend on contamination and feature design.

## 7) Future Enhancements
- Use rolling features (mean/std/diff)
- Train a supervised classifier if real labels available
- Stream inference from MQTT and visualise in SCADA dashboard
