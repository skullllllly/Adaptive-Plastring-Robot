
import json
import cv2
import numpy as np
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
RESULTS = BASE / "Results"

# Automatically locate the extracted defects JSON
candidates = list(RESULTS.rglob("defects.json"))

if len(candidates) == 0:
    raise FileNotFoundError(
        "Could not find defects.json inside Results"
    )

if len(candidates) > 1:
    raise RuntimeError(
        "Multiple defects.json files found:\n" +
        "\n".join(str(p) for p in candidates) +
        "\nPlease select the correct file explicitly."
    )

INPUT = candidates[0]
OUTPUT = INPUT.parent / "crack_measurements.json"

with open(INPUT, "r", encoding="utf-8") as f:
    defects = json.load(f)

measurements = []

for index, defect in enumerate(defects, start=1):

    polygon_data = defect.get("polygon_pixels", [])

    if len(polygon_data) < 3:
        print(f"Skipping defect {index}: invalid polygon")
        continue

    points = np.asarray(
        polygon_data, dtype=np.float32
    )

    image_width = int(defect["image_width"])
    image_height = int(defect["image_height"])

    mask = np.zeros(
        (image_height, image_width),
        dtype=np.uint8
    )

    points = np.round(points).astype(np.int32)

    cv2.fillPoly(mask, [points], 255)

    area = int(cv2.countNonZero(mask))

    # Find skeleton
    skeleton = cv2.ximgproc.thinning(mask)

    skeleton_pixels = np.argwhere(skeleton > 0)

    if len(skeleton_pixels) == 0 or area == 0:
        continue

    # Approximate centerline length
    length = float(len(skeleton_pixels))

    # Distance transform: radius from skeleton to boundary
    distance = cv2.distanceTransform(
        mask,
        cv2.DIST_L2,
        5
    )

    radii = distance[skeleton > 0]

    mean_width = float(2 * np.mean(radii))
    max_width = float(2 * np.max(radii))

    ys, xs = np.where(mask > 0)

    center_x = float(np.mean(xs))
    center_y = float(np.mean(ys))

    measurements.append({
        "defect_id": index,
        "image": defect["image"],
        "class_name": defect["class_name"],
        "confidence": defect["confidence"],
        "area_pixels": area,
        "centerline_length_pixels_approx": round(length, 2),
        "mean_width_pixels_approx": round(mean_width, 2),
        "max_width_pixels_approx": round(max_width, 2),
        "center_pixel": [
            round(center_x, 2),
            round(center_y, 2)
        ],
        "measurement_unit": "pixels"
    })

with open(OUTPUT, "w", encoding="utf-8") as f:
    json.dump(
        measurements,
        f,
        indent=2,
        ensure_ascii=False
    )

print("\n========== CRACK MEASUREMENT ==========")
print("Input:", INPUT)
print("Total defects:", len(defects))
print("Measured defects:", len(measurements))
print("Output:", OUTPUT)

for item in measurements[:10]:
    print(
        item["defect_id"],
        item["class_name"],
        "Area:", item["area_pixels"],
        "Length:", item["centerline_length_pixels_approx"],
        "Mean width:", item["mean_width_pixels_approx"]
    )

print("\nMeasurement completed successfully!")
