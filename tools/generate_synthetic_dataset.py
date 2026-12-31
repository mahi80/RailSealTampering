"""Generate synthetic seal-like images for pipeline smoke tests only."""
import argparse
import random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--count", type=int, default=100)
    parser.add_argument("--out", type=Path, default=Path("data/generated"))
    parser.add_argument("--seed", type=int, default=17)
    args = parser.parse_args()
    if not 1 <= args.count <= 10000:
        raise SystemExit("--count must be between 1 and 10000")
    rng = random.Random(args.seed)
    images, labels = args.out / "images", args.out / "labels"
    images.mkdir(parents=True, exist_ok=True)
    labels.mkdir(parents=True, exist_ok=True)
    try:
        font = ImageFont.truetype("DejaVuSans-Bold.ttf", 25)
    except OSError:
        font = ImageFont.load_default()
    for index in range(args.count):
        width, height = 640, 480
        image = Image.new("RGB", (width, height),
                          (rng.randint(35, 90), rng.randint(35, 75), 42))
        draw = ImageDraw.Draw(image)
        x1, y1 = rng.randint(100, 220), rng.randint(100, 180)
        box_w, box_h = rng.randint(190, 270), rng.randint(95, 135)
        x2, y2 = x1 + box_w, y1 + box_h
        draw.rounded_rectangle((x1, y1, x2, y2), radius=12,
                               fill=(220, 185, 80), outline=(30, 30, 30), width=5)
        draw.text((x1 + 12, y1 + box_h // 3),
                  f"DEMO-{rng.randint(100000, 999999)}", fill=(20, 20, 20), font=font)
        draw.line((x1 - 40, y1 + box_h // 2, x1, y1 + box_h // 2),
                  fill=(180, 180, 180), width=8)
        draw.line((x2, y1 + box_h // 2, x2 + 40, y1 + box_h // 2),
                  fill=(180, 180, 180), width=8)
        name = f"synthetic_{index:05d}"
        image.save(images / f"{name}.jpg", quality=92)
        cx, cy = (x1 + box_w / 2) / width, (y1 + box_h / 2) / height
        nw, nh = box_w / width, box_h / height
        (labels / f"{name}.txt").write_text(
            f"0 {cx:.6f} {cy:.6f} {nw:.6f} {nh:.6f}\n", encoding="utf-8")
    (args.out / "DATASET_NOTICE.txt").write_text(
        "SYNTHETIC DEMO DATA ONLY. Not real railway seal data.\n", encoding="utf-8")
    print(f"Generated {args.count} synthetic images in {args.out}")


if __name__ == "__main__":
    main()
