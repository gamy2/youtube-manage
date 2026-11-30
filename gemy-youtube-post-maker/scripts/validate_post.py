"""Check the upload PNGs for order, count, format, dimensions and file size."""

import argparse
from pathlib import Path
import re

from PIL import Image


def check_post(folder, expected_count=None):
    if not folder.is_dir():
        return [f"Output folder does not exist: {folder}"]
    images = sorted(
        path for path in folder.iterdir()
        if path.is_file() and path.suffix.lower() in (".png", ".jpg", ".jpeg", ".gif", ".webp")
        and path.name != "_preview.png"
    )
    errors = []
    if not 3 <= len(images) <= 6 or (expected_count is not None and len(images) != expected_count):
        errors.append(f"Expected {expected_count or '3–6'} upload images. Found {len(images)}.")
    expected = [f"{number:02d}.png" for number in range(1, len(images) + 1)]
    if [image.name for image in images] != expected:
        errors.append("Upload images must be PNGs numbered consecutively from 01.png.")
    for path in images:
        try:
            if not re.fullmatch(r"\d{2}\.png", path.name):
                continue
            if path.stat().st_size > 16_000_000:
                errors.append(f"{path.name} exceeds 16 MB.")
            with Image.open(path) as image:
                if image.format != "PNG" or image.size != (1080, 1080) or image.n_frames != 1:
                    errors.append(f"{path.name} must be a static PNG at 1080 × 1080.")
                image.verify()
        except (OSError, SyntaxError, ValueError) as error:
            errors.append(f"{path.name} could not be read: {error}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--expected-count", type=int, choices=range(3, 7))
    args = parser.parse_args()
    errors = check_post(args.folder, args.expected_count)
    if errors:
        parser.exit(1, "\n".join(f"خطأ: {error}" for error in errors) + "\n")
    print("OK. Upload PNGs passed validation.")


if __name__ == "__main__":
    main()
