
from pathlib import Path
import yaml

# Dataset path
DATASET = Path(
    r"D:\adaptive_plastering_robot\data\wall crack.v2i.yolov11"
)

# Read dataset configuration
yaml_file = DATASET / "data.yaml"

with open(yaml_file, "r", encoding="utf-8") as f:
    config = yaml.safe_load(f)

print("\n========== DATASET INFO ==========")
print("Classes:", config["names"])
print("Number of classes:", config["nc"])

# Check image and label folders
for split in ["train", "valid", "test"]:
    image_dir = DATASET / split / "images"
    label_dir = DATASET / split / "labels"

    images = list(image_dir.glob("*")) if image_dir.exists() else []
    labels = list(label_dir.glob("*.txt")) if label_dir.exists() else []

    print(f"\n{split.upper()}")
    print("Images:", len(images))
    print("Labels:", len(labels))

    if not image_dir.exists() or not label_dir.exists():
        print("WARNING: Folder missing!")

print("\nDataset inspection finished.")
