
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

DATA = BASE / "data" / "wall crack.v2i.yolov11"
IMAGE = "00010_jpg.rf.5364f543de3348d7a9287a52c78927b0.jpg"

label_file = DATA / "test" / "labels" / (
    Path(IMAGE).stem + ".txt"
)

print("Label file:", label_file)

if not label_file.exists():
    print("ERROR: Label file not found")
else:
    lines = label_file.read_text(
        encoding="utf-8"
    ).strip().splitlines()

    print("Number of annotations:", len(lines))

    for i, line in enumerate(lines[:5], 1):
        values = line.split()
        print(f"\nAnnotation {i}")
        print("Number of values:", len(values))
        print("Data:", line)
