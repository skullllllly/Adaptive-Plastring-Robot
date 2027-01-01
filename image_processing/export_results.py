import json
import csv
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter

# =====================================
# Project paths
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_CSV = (
    BASE_DIR / "Results" / "repair_decisions" / "repair_decisions.csv"
)

OUTPUT_DIR = BASE_DIR / "Results" / "matlab_export"

OUTPUT_JSON = OUTPUT_DIR / "robot_input.json"
OUTPUT_CSV = OUTPUT_DIR / "robot_input.csv"
README = OUTPUT_DIR / "README.txt"

# =====================================
# Read existing repair decisions
# =====================================

if not INPUT_CSV.exists():
    raise FileNotFoundError(f"Missing input file: {INPUT_CSV}")

with open(INPUT_CSV, "r", encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    records = list(reader)

if not records:
    raise ValueError("No defect records found.")

required_fields = [
    "image",
    "defect_id",
    "confidence",
    "area_pixels",
    "centerline_length_pixels",
    "mean_width_pixels",
    "max_width_pixels",
    "measurement_unit",
    "severity",
    "recommended_action"
]

missing = set(required_fields) - set(records[0].keys())

if missing:
    raise ValueError(f"Missing fields: {missing}")

# =====================================
# Prepare MATLAB-compatible records
# =====================================

defect_data = []

for row in records:

    defect = {
        "defect_id": int(row["defect_id"]),
        "image": row["image"],
        "confidence": float(row["confidence"]),
        "area_pixels": float(row["area_pixels"]),
        "centerline_length_pixels": float(
            row["centerline_length_pixels"]
        ),
        "mean_width_pixels": float(row["mean_width_pixels"]),
        "max_width_pixels": float(row["max_width_pixels"]),
        "measurement_unit": row["measurement_unit"],
        "severity": row["severity"],
        "recommended_action": row["recommended_action"]
    }

    defect_data.append(defect)

# =====================================
# Statistics
# =====================================

severity_counts = Counter(
    item["severity"] for item in defect_data
)

# =====================================
# Final JSON structure
# =====================================

output_data = {
    "project": "Adaptive Plastering Robot",

    "generated_at": datetime.now(timezone.utc).isoformat(),

    "total_defects": len(defect_data),

    "measurement_unit": "pixels",

    "coordinate_system": {
        "origin": "top_left",
        "x_direction": "right",
        "y_direction": "down",
        "robot_coordinates_available": False,
        "calibration_required": True
    },

    "severity_summary": dict(severity_counts),

    "defects": defect_data
}

# =====================================
# Export files
# =====================================

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
    json.dump(
        output_data,
        f,
        indent=4,
        ensure_ascii=False,
        allow_nan=False
    )

with open(OUTPUT_CSV, "w", encoding="utf-8-sig", newline="") as f:

    writer = csv.DictWriter(
        f,
        fieldnames=required_fields
    )

    writer.writeheader()
    writer.writerows(records)

# =====================================
# Create documentation
# =====================================

readme_text = """
ADAPTIVE PLASTERING ROBOT
PYTHON TO MATLAB DATA EXPORT

Files:
1. robot_input.json
2. robot_input.csv

Total detected defects: {}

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
""".format(len(defect_data))

README.write_text(readme_text.strip(), encoding="utf-8")

# =====================================
# Final report
# =====================================

print("\n===================================")
print("MATLAB EXPORT COMPLETED")
print("===================================")

print("Total defects:", len(defect_data))

for severity, count in severity_counts.items():
    print(f"{severity}: {count}")

print("\nGenerated files:")

print("JSON:", OUTPUT_JSON)
print("CSV:", OUTPUT_CSV)
print("README:", README)

print("\nAll files exported successfully!")