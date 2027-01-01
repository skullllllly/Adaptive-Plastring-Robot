
from ultralytics import YOLO
from pathlib import Path
import argparse
import json
import csv

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True, help="Path to best.pt")
    parser.add_argument("--source", required=True, help="Image file or folder")
    parser.add_argument("--output", default="output", help="Output folder")
    parser.add_argument("--conf", type=float, default=0.25)
    args = parser.parse_args()

    model_path = Path(args.model)
    source_path = Path(args.source)
    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)

    if not model_path.is_file():
        raise FileNotFoundError(f"Model not found: {model_path}")
    if not source_path.exists():
        raise FileNotFoundError(f"Image source not found: {source_path}")

    model = YOLO(str(model_path))
    all_defects = []

    results = model.predict(
        source=str(source_path),
        conf=args.conf,
        imgsz=640,
        save=True,
        project=str(output_dir),
        name="annotated",
        device="cpu",
        stream=True
    )

    for result in results:
        image_name = Path(result.path).name
        height, width = result.orig_shape

        boxes = result.boxes
        masks = result.masks
        polygons = masks.xy if masks is not None else []

        if boxes is None:
            continue

        for i, box in enumerate(boxes):
            x1, y1, x2, y2 = map(float, box.xyxy[0].tolist())
            class_id = int(box.cls[0].item())
            confidence = float(box.conf[0].item())

            polygon = []
            if i < len(polygons):
                polygon = [
                    [round(float(x), 2), round(float(y), 2)]
                    for x, y in polygons[i].tolist()
                ]

            defect = {
                "image": image_name,
                "image_width": int(width),
                "image_height": int(height),
                "class_id": class_id,
                "class_name": str(model.names[class_id]),
                "confidence": round(confidence, 5),
                "bbox_xyxy_pixels": [
                    round(x1, 2), round(y1, 2),
                    round(x2, 2), round(y2, 2)
                ],
                "center_pixel": [
                    round((x1 + x2) / 2, 2),
                    round((y1 + y2) / 2, 2)
                ],
                "polygon_pixels": polygon
            }
            all_defects.append(defect)

    json_path = output_dir / "defects.json"
    with json_path.open("w", encoding="utf-8") as f:
        json.dump(all_defects, f, indent=2, ensure_ascii=False)

    csv_path = output_dir / "defects.csv"
    columns = [
        "image", "image_width", "image_height",
        "class_id", "class_name", "confidence",
        "x1", "y1", "x2", "y2", "center_x", "center_y",
        "polygon_pixels"
    ]

    with csv_path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        writer.writeheader()

        for d in all_defects:
            x1, y1, x2, y2 = d["bbox_xyxy_pixels"]
            cx, cy = d["center_pixel"]
            writer.writerow({
                "image": d["image"],
                "image_width": d["image_width"],
                "image_height": d["image_height"],
                "class_id": d["class_id"],
                "class_name": d["class_name"],
                "confidence": d["confidence"],
                "x1": x1, "y1": y1, "x2": x2, "y2": y2,
                "center_x": cx, "center_y": cy,
                "polygon_pixels": json.dumps(d["polygon_pixels"])
            })

    print(f"Detected defects: {len(all_defects)}")
    print(f"JSON saved: {json_path.resolve()}")
    print(f"CSV saved:  {csv_path.resolve()}")
    print("Model classes:", model.names)

if __name__ == "__main__":
    main()
