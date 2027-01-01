
from pathlib import Path
import cv2
import random
import shutil

BASE = Path(__file__).resolve().parent.parent
SOURCE = BASE / "data" / "DeepCrack"
DEST = BASE / "data" / "DeepCrack_YOLO"

random.seed(42)

# Create YOLO folders
for split in ["train", "valid", "test"]:
    (DEST / split / "images").mkdir(parents=True, exist_ok=True)
    (DEST / split / "labels").mkdir(parents=True, exist_ok=True)


def convert_mask(mask_path, label_path):
    mask = cv2.imread(str(mask_path), cv2.IMREAD_GRAYSCALE)

    if mask is None:
        raise ValueError(f"Cannot read mask: {mask_path}")

    _, binary = cv2.threshold(mask, 127, 255, cv2.THRESH_BINARY)

    contours, _ = cv2.findContours(
        binary,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    h, w = binary.shape
    polygons = []

    for contour in contours:
        if cv2.contourArea(contour) < 3:
            continue

        epsilon = 0.001 * cv2.arcLength(contour, True)
        polygon = cv2.approxPolyDP(contour, epsilon, True)

        points = polygon.reshape(-1, 2)

        if len(points) < 3:
            continue

        coords = []
        for x, y in points:
            coords.extend([
                max(0, min(1, x / w)),
                max(0, min(1, y / h))
            ])

        polygons.append("0 " + " ".join(map(str, coords)))

    label_path.write_text(
        "\n".join(polygons),
        encoding="utf-8"
    )

    return len(polygons)


def process_split(image_dir, label_dir, output_split):
    images = sorted(image_dir.glob("*.jpg"))
    processed = 0

    for img in images:
        mask = label_dir / (img.stem + ".png")

        if not mask.exists():
            print("Missing mask:", img.name)
            continue

        destination_img = DEST / output_split / "images" / img.name
        destination_label = DEST / output_split / "labels" / (img.stem + ".txt")

        shutil.copy2(img, destination_img)
        convert_mask(mask, destination_label)

        processed += 1

    print(output_split, ":", processed, "images converted")
    return processed


# Original training data: 80% train, 20% validation
train_images = sorted((SOURCE / "train_img").glob("*.jpg"))
random.shuffle(train_images)

cut = int(len(train_images) * 0.8)

train_part = train_images[:cut]
valid_part = train_images[cut:]


def process_selected(images, split):
    count = 0

    for img in images:
        mask = SOURCE / "train_lab" / (img.stem + ".png")

        if not mask.exists():
            print("Missing:", mask.name)
            continue

        shutil.copy2(img, DEST / split / "images" / img.name)

        convert_mask(
            mask,
            DEST / split / "labels" / (img.stem + ".txt")
        )
        count += 1

    print(split, ":", count, "images")


process_selected(train_part, "train")
process_selected(valid_part, "valid")

# Original independent test set
process_split(
    SOURCE / "test_img",
    SOURCE / "test_lab",
    "test"
)

# Create dataset configuration
yaml_text = f"""path: {DEST.as_posix()}
train: train/images
val: valid/images
test: test/images

nc: 1
names:
  0: crack
"""

(DEST / "data.yaml").write_text(yaml_text, encoding="utf-8")

print("\nDataset preparation completed!")
print("Dataset:", DEST)
print("Configuration:", DEST / "data.yaml")
