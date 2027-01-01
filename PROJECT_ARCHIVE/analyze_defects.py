
import json
import cv2
import numpy as np
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

INPUT = BASE / "Results" / "defect_extraction_test" / "defects.json"
OUTPUT = BASE / "Results" / "defect_extraction_test" / "defect_analysis.json"

with open(INPUT, "r", encoding="utf-8") as f:
    defects = json.load(f)

analyzed = []

for defect in defects:

    polygon = np.array(
        defect["polygon_pixels"],
        dtype=np.float32
    )

    if len(polygon) < 3:
        print("Skipping invalid polygon")
        continue

    polygon = np.round(polygon).astype(np.int32)

    width = defect["image_width"]
    height = defect["image_height"]

    mask = np.zeros((height, width), dtype=np.uint8)

    cv2.fillPoly(mask, [polygon], 1)

    area = int(np.count_nonzero(mask))

    contours, _ = cv2.findContours(
        mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_NONE
    )

    if not contours:
        continue

    contour = max(contours, key=cv2.contourArea)

    length = float(cv2.arcLength(contour, False))

    ys, xs = np.where(mask > 0)

    if len(xs) == 0:
        continue

    center_x = float(np.mean(xs))
    center_y = float(np.mean(ys))

    # Approximate mean width from mask area / skeleton length
    skeleton = cv2.ximgproc.thinning(mask)

    skeleton_length = int(np.count_nonzero(skeleton))

    mean_width = (
        area / skeleton_length
        if skeleton_length > 0 else 0
    )

    analyzed.append({
        "image": defect["image"],
        "class_name": defect["class_name"],
        "confidence": defect["confidence"],
        "area_pixels": area,
        "contour_perimeter_pixels": round(length, 2),
        "skeleton_length_pixels": skeleton_length,
        "estimated_mean_width_pixels": round(mean_width, 2),
        "center_pixel": [
            round(center_x, 2),
            round(center_y, 2)
        ]
    })

with open(OUTPUT, "w", encoding="utf-8") as f:
    json.dump(analyzed, f, indent=2, ensure_ascii=False)

print("Analysis completed!")
print("Analyzed defects:", len(analyzed))
print("Saved:", OUTPUT)
