
import cv2
import numpy as np
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
DATA = BASE / "data" / "DeepCrack"

OUTPUT = BASE / "Results" / "deepcrack_inspection"
OUTPUT.mkdir(parents=True, exist_ok=True)

for split in ["train", "test"]:

    image_dir = DATA / f"{split}_img"
    mask_dir = DATA / f"{split}_lab"

    images = sorted(image_dir.glob("*.jpg"))

    print(f"\n===== {split.upper()} =====")
    print("Images:", len(images))

    checked = 0

    for image_path in images[:10]:

        mask_path = mask_dir / (image_path.stem + ".png")

        if not mask_path.exists():
            print("Missing mask:", image_path.name)
            continue

        image = cv2.imread(str(image_path))
        mask = cv2.imread(str(mask_path), cv2.IMREAD_GRAYSCALE)

        if image is None or mask is None:
            print("Cannot read:", image_path.name)
            continue

        if image.shape[:2] != mask.shape[:2]:
            print("SIZE MISMATCH:", image_path.name)
            print("Image:", image.shape, "Mask:", mask.shape)
            continue

        binary = (mask > 127).astype(np.uint8)

        coverage = binary.mean() * 100

        overlay = image.copy()

        # Highlight crack pixels in red
        overlay[binary > 0] = [0, 0, 255]

        result = cv2.addWeighted(
            image, 0.65, overlay, 0.35, 0
        )

        output_file = OUTPUT / f"{split}_{image_path.stem}.jpg"

        cv2.imwrite(str(output_file), result)

        print(
            image_path.name,
            "| Dimensions:", image.shape[:2],
            "| Coverage:", round(coverage, 2), "%"
        )

        checked += 1

    print("Successfully inspected:", checked)

print("\nInspection completed.")
print("Output folder:", OUTPUT)
