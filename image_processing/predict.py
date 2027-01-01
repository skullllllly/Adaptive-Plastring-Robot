
from pathlib import Path
from ultralytics import YOLO
import cv2

# Project paths
ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = ROOT / "best.pt"
INPUT_DIR = ROOT / "data" / "DeepCrack" / "test_img"
OUTPUT_DIR = ROOT / "Results" / "deepcrack_predictions"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load trained segmentation model
if not MODEL_PATH.exists():
    raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

model = YOLO(str(MODEL_PATH))

# Run predictions
image_paths = list(INPUT_DIR.glob("*.*"))

if not image_paths:
    raise FileNotFoundError(f"No images found in {INPUT_DIR}")

results = model.predict(
    source=[str(p) for p in image_paths],
    conf=0.25,
    save=True,
    project=str(OUTPUT_DIR.parent),
    name=OUTPUT_DIR.name,
    exist_ok=True
)

print(f"Processed images: {len(results)}")
print(f"Results saved to: {OUTPUT_DIR}")
