"""Make local contact sheets of manuscript margins for visual triage."""

import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageOps

COLUMNS = 6
WIDTH, HEIGHT, LABEL = 220, 840, 30


def margin(image, side, percent):
    width = max(1, round(image.width * percent / 100))
    x = 0 if side == "left" else image.width - width
    strip = image.crop((x, 0, x + width, image.height))
    if strip.mode.startswith("I;16"):
        strip = strip.convert("I").point(lambda value: value * (1 / 257)).convert("L")
    elif strip.mode in ("I", "F"):
        raise ValueError(f"Unsupported pixel mode: {strip.mode}")
    strip = strip.convert("RGB")
    strip.thumbnail((WIDTH - 4, HEIGHT))
    return strip


def make_sheets(paths, output, percent=20):
    """Keep input order and use a unique number for every strip."""
    if not 1 <= percent <= 50:
        raise ValueError("Margin percentage must be between 1 and 50")
    output.mkdir(mode=0o700, parents=True)
    mapping = {}
    for page, path in enumerate(paths):
        with Image.open(path) as source:
            if getattr(source, "n_frames", 1) != 1:
                raise ValueError(f"Expected a single page: {path}")
            image = ImageOps.exif_transpose(source)
        for offset, side in enumerate(("left", "right")):
            index = page * 2 + offset
            number, column = divmod(index, COLUMNS)
            if column == 0:
                sheet = Image.new("RGB", (WIDTH * COLUMNS, HEIGHT + LABEL), "white")
                filename = f"sheet-{number + 1:04}.png"
            key = f"{index + 1:04}"
            mapping[key] = {"sheet": filename, "source": str(path.resolve()), "side": side}
            strip = margin(image, side, percent)
            x = column * WIDTH
            sheet.paste(strip, (x + (WIDTH - strip.width) // 2, LABEL))
            ImageDraw.Draw(sheet).text((x + 8, 6), f"{key} {side}", fill="black")
            if column == COLUMNS - 1 or index == len(paths) * 2 - 1:
                sheet.save(output / filename)
    (output / "index.json").write_text(
        json.dumps(mapping, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New directory for sheets and index")
    parser.add_argument("pages", type=Path, nargs="+", help="Local single-page images in order")
    parser.add_argument("--percent", type=int, default=20, help="Width per edge (1-50)")
    args = parser.parse_args()
    try:
        make_sheets(args.pages, args.output, args.percent)
    except (OSError, ValueError, Image.DecompressionBombError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
