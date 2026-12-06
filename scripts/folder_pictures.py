#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow"]
# ///
"""Make folder.jpg from up to 4 recipe pictures.

Usage: uv run scripts/folder_pictures.py [ROOT] [--force]
"""
import argparse
import os
from pathlib import Path

from PIL import Image, ImageOps

COVER_NAME = "folder"
COVER_EXT = ".jpg"
IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp"}
SKIP_DIRS = {"_site"}
MAX_IMAGES = 4
WIDTH = 1200
HEIGHT = 600
GAP = 6
GAP_COLOR = (255, 255, 255)
JPEG_QUALITY = 85


def list_images(folder):
    """Return sorted pictures, without the cover."""
    return sorted(
        p
        for p in folder.iterdir()
        if p.suffix.lower() in IMAGE_EXTS and p.stem.lower() != COVER_NAME
    )[:MAX_IMAGES]


def split(start, size, parts):
    """Cut a span into parts with gaps."""
    cell = (size - GAP * (parts - 1)) // parts
    return [(start + i * (cell + GAP), cell) for i in range(parts)]


def pick_layout(count):
    """Return one (x, y, w, h) box per image."""
    if count == 1:
        return [(0, 0, WIDTH, HEIGHT)]
    cols = split(0, WIDTH, 2)
    if count == 2:
        return [(x, 0, w, HEIGHT) for x, w in cols]
    rows = split(0, HEIGHT, 2)
    if count == 3:
        (lx, lw), (rx, rw) = cols
        return [(lx, 0, lw, HEIGHT)] + [(rx, y, rw, h) for y, h in rows]
    return [(x, y, w, h) for y, h in rows for x, w in cols]


def build_montage(paths):
    """Join pictures into one canvas."""
    canvas = Image.new("RGB", (WIDTH, HEIGHT), GAP_COLOR)
    for path, (x, y, w, h) in zip(paths, pick_layout(len(paths))):
        with Image.open(path) as src:
            tile = ImageOps.exif_transpose(src).convert("RGB")
        canvas.paste(ImageOps.fit(tile, (w, h)), (x, y))
    return canvas


def process_folder(folder, force):
    """Write cover for one folder."""
    target = folder / (COVER_NAME + COVER_EXT)
    existing = [p for p in folder.iterdir() if p.stem.lower() == COVER_NAME]
    if existing and not force:
        print(f"skip   {folder} (cover exists)")
        return
    paths = list_images(folder)
    if not paths:
        return
    for old in existing:
        old.unlink()
    build_montage(paths).save(target, quality=JPEG_QUALITY, optimize=True)
    print(f"wrote  {target} ({len(paths)} pictures)")


def main():
    default_root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, default=default_root)
    parser.add_argument("--force", action="store_true", help="replace covers")
    args = parser.parse_args()

    for current, dirs, _ in os.walk(args.root):
        dirs[:] = sorted(
            d for d in dirs if not d.startswith(".") and d not in SKIP_DIRS
        )
        if Path(current) != args.root:
            process_folder(Path(current), args.force)


if __name__ == "__main__":
    main()
