from ultralytics import YOLO
from pathlib import Path

DATA_YAML = Path(
    r"D:\adaptive_plastering_robot\data\wall crack.v2i.yolov11\data.yaml"
)

if not DATA_YAML.exists():
    raise FileNotFoundError(f"Dataset not found: {DATA_YAML}")

model = YOLO("yolo11n-seg.pt")

results = model.train(
    data=str(DATA_YAML),
    epochs=50,
    imgsz=640,
    batch=4,
    workers=0,
    project="Results",
    name="crack_segmentation",
    device="cpu",
    patience=10,
    exist_ok=True
)

print("Training completed!")
print("Best model:", Path("Results/crack_segmentation/weights/best.pt").resolve())