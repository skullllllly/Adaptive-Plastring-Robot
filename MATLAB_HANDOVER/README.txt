ADAPTIVE PLASTERING ROBOT
PYTHON TO MATLAB DATA EXPORT

Files:
1. robot_input.json
2. robot_input.csv

Total detected defects: 554

Measurement unit: pixels

JSON structure:
- project
- generated_at
- total_defects
- measurement_unit
- coordinate_system
- severity_summary
- defects

Each defect contains:
- defect_id
- image
- confidence
- area_pixels
- centerline_length_pixels
- mean_width_pixels
- max_width_pixels
- measurement_unit
- severity
- recommended_action

IMPORTANT:
Measurements are in image pixels.
They are NOT physical dimensions in mm or cm.

Camera calibration and robot coordinate transformation
are required before physical robot movement.

Severity and recommended actions are preliminary
software classifications and require engineering validation.