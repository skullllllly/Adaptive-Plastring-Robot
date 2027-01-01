
import json
import cv2
import numpy as np
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

INPUT = BASE / "Results" / "defect_extraction_test" / "defects.json"

with open(INPUT, encoding="utf-8") as f:
    defects = json.load(f)

print("Total defects:", len(defects))

for d in defects[:10]:

    h = d["image_height"]
    w = d["image_width"]

    polygon = np.array(
        d["polygon_pixels"], dtype=np.float32
    )

    if len(polygon) < 3:
        print("Invalid polygon:", d["image"])
        continue

    x_min, y_min = polygon.min(axis=0)
    x_max, y_max = polygon.max(axis=0)

    mask = np.zeros((h, w), dtype=np.uint8)

    polygon = np.round(polygon).astype(np.int32)
    cv2.fillPoly(mask, [polygon], 255)

    area = cv2.countNonZero(mask)
    area_ratio = area / (w * h) * 100

    print("\nImage:", d["image"])
    print("Image dimensions:", w, "x", h)
    print("Polygon bounds:", 
          round(x_min, 1), round(y_min, 1),
          round(x_max, 1), round(y_max, 1))
    print("Mask area:", area)
    print("Image coverage:", round(area_ratio, 2), "%")
