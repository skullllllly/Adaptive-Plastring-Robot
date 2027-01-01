from pathlib import Path
import json
import csv

ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = ROOT / "Results" / "deepcrack_measurements" / "crack_measurements.json"
OUTPUT_DIR = ROOT / "Results" / "repair_decisions"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

with open(INPUT_FILE, "r", encoding="utf-8") as f:
    records = json.load(f)

decisions = []

for crack in records:
    width = crack["mean_width_pixels"]
    confidence = crack["confidence"]

    if confidence < 0.25:
        severity = "Low Confidence"
        action = "Manual Inspection"
    elif width < 3:
        severity = "Low"
        action = "Monitor"
    elif width < 7:
        severity = "Medium"
        action = "Minor Plaster Repair"
    else:
        severity = "High"
        action = "Major Plaster Repair"

    decisions.append({
        **crack,
        "severity": severity,
        "recommended_action": action
    })

output_file = OUTPUT_DIR / "repair_decisions.csv"

with open(output_file, "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=decisions[0].keys())
    writer.writeheader()
    writer.writerows(decisions)

print("Repair decision completed!")
print("Total cracks:", len(decisions))
print("Saved:", output_file)

for level in ["Low", "Medium", "High", "Low Confidence"]:
    count = sum(1 for d in decisions if d["severity"] == level)
    print(f"{level}: {count}")