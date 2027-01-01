from pathlib import Path
from collections import Counter

BASE = Path(__file__).resolve().parent.parent
DATA = BASE / "data" / "wall crack.v2i.yolov11"

for split in ["train", "valid", "test"]:
    folder = DATA / split / "labels"

    print(f"\n{'=' * 45}")
    print(f"Split: {split}")

    if not folder.exists():
        print("Labels folder not found!")
        continue

    files = list(folder.glob("*.txt"))
    point_counts = Counter()
    rectangle_count = 0
    total = 0

    for file in files:
        for line in file.read_text(encoding="utf-8").splitlines():
            values = line.split()

            if len(values) < 7 or (len(values) - 1) % 2 != 0:
                continue

            coords = list(map(float, values[1:]))
            xs = coords[0::2]
            ys = coords[1::2]

            points = len(xs)
            point_counts[points] += 1
            total += 1

            if len(set(xs)) <= 2 and len(set(ys)) <= 2:
                rectangle_count += 1

    print("Label files:", len(files))
    print("Total annotations:", total)
    print("Points per polygon:", dict(point_counts))
    print("Rectangle-like polygons:", rectangle_count)

    if total:
        print(
            "Rectangle percentage:",
            round(rectangle_count / total * 100, 2),
            "%"
        )