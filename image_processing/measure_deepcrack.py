
from pathlib import Path
import json
import cv2
import numpy as np
from ultralytics import YOLO

ROOT = Path(__file__).resolve().parent.parent

MODEL = ROOT / "best.pt"
IMAGE_DIR = ROOT / "data" / "DeepCrack" / "test_img"
OUTPUT_DIR = ROOT / "Results" / "deepcrack_measurements"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

model = YOLO(str(MODEL))
records = []

for image_path in IMAGE_DIR.glob("*"):
    if not image_path.is_file():
        continue

    image = cv2.imread(str(image_path))
    if image is None:
        continue

    result = model.predict(
        source=image,
        conf=0.25,
        verbose=False
    )[0]

    if result.masks is None:
        continue

    for i, polygon in enumerate(result.masks.xy):
        points = np.round(polygon).astype(np.int32)

        mask = np.zeros(image.shape[:2], dtype=np.uint8)
        cv2.fillPoly(mask, [points], 255)

        area = int(cv2.countNonZero(mask))

        skeleton = cv2.ximgproc.thinning(mask)

        length = float(
            cv2.countNonZero(skeleton)
        )

        dist = cv2.distanceTransform(
            mask, cv2.DIST_L2, 5
        )

        widths = dist[skeleton > 0] * 2

        mean_width = float(np.mean(widths)) if len(widths) else 0
        max_width = float(np.max(widths)) if len(widths) else 0

        records.append({
            "image": image_path.name,
            "defect_id": i + 1,
            "confidence": float(result.boxes.conf[i]),
            "area_pixels": area,
            "centerline_length_pixels": round(length, 2),
            "mean_width_pixels": round(mean_width, 2),
            "max_width_pixels": round(max_width, 2),
            "measurement_unit": "pixels"
        })

output_file = OUTPUT_DIR / "crack_measurements.json"

with open(output_file, "w", encoding="utf-8") as f:
    json.dump(records, f, indent=4, ensure_ascii=False)

print("Measurement completed!")
print("Total detected cracks:", len(records))
print("Saved:", output_file)
