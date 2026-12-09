"""Measure the effect of a crop on object-detection annotations."""
import argparse
import json
from collections import Counter
from pathlib import Path


def rectangle(value, width, height):
    if not isinstance(value, list) or len(value) != 4 or any(type(x) is not int for x in value):
        raise ValueError("rectangles require four integer edges")
    left, top, right, bottom = value
    if not (0 <= left < right <= width and 0 <= top < bottom <= height):
        raise ValueError("rectangle is empty or outside image")
    return value


def audit(data):
    if not isinstance(data, dict):
        raise ValueError("expected an image annotation object")
    width, height = data.get("width"), data.get("height")
    if any(type(x) is not int or x <= 0 for x in (width, height)):
        raise ValueError("expected positive integer image dimensions")
    cx, cy, cr, cb = rectangle(data.get("crop"), width, height)
    if not isinstance(data.get("objects"), list):
        raise ValueError("expected an objects list")
    seen = set()
    results = []
    counts = Counter(full=0, partial=0, outside=0)
    for obj in data["objects"]:
        key = obj.get("id") if isinstance(obj, dict) else None
        if not isinstance(key, str) or not key.strip() or key in seen:
            raise ValueError("object IDs must be unique nonempty strings")
        seen.add(key)
        x, y, r, b = rectangle(obj.get("box"), width, height)
        left, top, right, bottom = max(x, cx), max(y, cy), min(r, cr), min(b, cb)
        visible = max(0, right - left) * max(0, bottom - top)
        area = (r - x) * (b - y)
        status = "outside"
        box = None
        if visible:
            box = [left - cx, top - cy, right - cx, bottom - cy]
            status = "full" if visible == area else "partial"
        counts[status] += 1
        results.append(dict(id=key, status=status, visible_area=visible, original_area=area,
                            visible_fraction=visible / area, crop_box=box))
    return dict(counts=counts, objects=results)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("annotations", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(audit(json.loads(args.annotations.read_text(encoding="utf-8-sig"))), indent=2))
    except (OSError, ValueError) as error:
        parser.exit(2, f"Invalid input: {error}\n")
