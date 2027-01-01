import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
INPUT = BASE / "Results" / "defect_extraction_test" / "defects.json"

with open(INPUT, "r", encoding="utf-8") as f:
    defects = json.load(f)

for i, d in enumerate(defects[:5], start=1):
    print("\n" + "=" * 50)
    print("Record:", i)
    print("Image:", d.get("image"))
    print("Confidence:", d.get("confidence"))
    print("Bounding box:", d.get("bbox"))
    print("Center:", d.get("center_pixel"))

    polygon = d.get("polygon_pixels", [])
    print("Polygon points:", len(polygon))
    print("First 15 polygon points:")
    for point in polygon[:15]:
        print(point)