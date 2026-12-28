"""Convert every JPG in a folder to PNG."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from PIL import Image, ImageOps

JPG_SUFFIXES = {".jpg", ".jpeg"}


def convert_image(source: Path, target: Path) -> None:
    """Save source as a PNG, applying its EXIF rotation."""
    with Image.open(source) as image:
        image = ImageOps.exif_transpose(image)
        if image.mode not in ("L", "RGB"):
            image = image.convert("RGB")  # PNG cannot store CMYK
        try:
            image.save(target, "PNG")
        except BaseException:
            target.unlink(missing_ok=True)  # don't leave a broken file behind
            raise


def convert_folder(
    input_folder: Path, output_folder: Path, overwrite: bool = False
) -> tuple[int, int, int]:
    """Convert all JPGs in a folder. Return (converted, skipped, failed)."""
    converted = skipped = failed = 0
    written: set[Path] = set()
    output_folder.mkdir(parents=True, exist_ok=True)

    for source in sorted(input_folder.iterdir()):
        if not source.is_file() or source.suffix.lower() not in JPG_SUFFIXES:
            continue
        target = output_folder / f"{source.stem}.png"
        if target in written or (target.exists() and not overwrite):
            print(f"Skipped {source.name}: {target.name} already exists")
            skipped += 1
            continue
        try:
            convert_image(source, target)
        except (OSError, ValueError, Image.DecompressionBombError) as error:
            print(f"Failed {source.name}: {error}", file=sys.stderr)
            failed += 1
        else:
            print(f"Converted {source.name} -> {target.name}")
            written.add(target)
            converted += 1

    return converted, skipped, failed


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_folder", type=Path, help="folder containing JPG files")
    parser.add_argument("output_folder", type=Path, nargs="?", help="where to save PNGs (default: same folder)")
    parser.add_argument("--overwrite", action="store_true", help="replace PNGs that already exist")
    args = parser.parse_args(argv)

    if not args.input_folder.is_dir():
        parser.error(f"not a folder: {args.input_folder}")

    converted, skipped, failed = convert_folder(
        args.input_folder, args.output_folder or args.input_folder, args.overwrite
    )
    print(f"Done: {converted} converted, {skipped} skipped, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
