# Adaptive Plastering Robot

## Project Overview

An AI-powered adaptive plastering robot designed to detect and analyze wall cracks, assess structural surface defects, and support automated plastering and repair decisions.

The project combines computer vision, deep learning, image processing, and robotic system integration using MATLAB and Simulink.

## Main Components

### 1. Crack Detection
- YOLO11-based crack segmentation.
- DeepCrack dataset processing.
- Detection of crack regions using computer vision.

### 2. Crack Measurement
- Crack area estimation.
- Centerline length estimation.
- Mean and maximum crack width estimation.
- Detection confidence analysis.

### 3. Repair Decision System
- Classification of cracks into Low, Medium, and High severity.
- Generation of recommended repair actions.

### 4. MATLAB & Simulink Integration
The Python processing pipeline exports structured data for robotic integration.

**Data exchange files:**
- `robot_input.csv`
- `robot_input.json`

These files contain crack measurements, confidence scores, severity classifications, and recommended repair actions.

## Project Structure

```text
Adaptive-Plastering-Robot/
│
├── image_processing/
│   ├── predict.py
│   ├── extract_defects.py
│   ├── crack_measurement.py
│   └── analyze_defects.py
│
├── matlab/
│
├── Results/
│   └── matlab_export/
│       ├── README.txt
│       ├── robot_input.csv
│       └── robot_input.json
│
└── .gitignore
```

## Technologies Used

- Python
- YOLO11 Segmentation
- Ultralytics
- OpenCV
- NumPy
- MATLAB
- Simulink

## Dataset and Model

The project uses the DeepCrack dataset and a trained YOLO11 segmentation model.

Large datasets, trained model weights, and local runtime files are maintained separately from the GitHub repository.

## Current Status

- AI-based crack detection completed.
- Crack measurement pipeline completed.
- Repair severity classification completed.
- MATLAB/Simulink data export prepared.
- Robotic integration is the next development stage.

## Team Collaboration

This project is developed collaboratively, combining AI-based defect detection and analysis with MATLAB/Simulink robotic system integration.
