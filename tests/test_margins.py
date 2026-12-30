"""Synthetic pages only."""

import json
import tempfile
import unittest
from pathlib import Path

from unittest.mock import patch

try:
    from PIL import Image
except ModuleNotFoundError:
    raise unittest.SkipTest("Margin tests require Pillow")

from tools import margins


class MarginTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.output = self.root / "sheets"

    def test_edges_and_width(self):
        page = Image.new("RGB", (10, 20), "white")
        page.paste("red", (0, 0, 2, 20))
        page.paste("blue", (8, 0, 10, 20))
        for side, color in [("left", (255, 0, 0)), ("right", (0, 0, 255))]:
            strip = margins.margin(page, side, 20)
            self.assertEqual(strip.size, (2, 20))
            self.assertEqual(strip.getcolors(), [(40, color)])

    def test_order_duplicate_names_and_partial_sheet(self):
        paths = []
        for folder in ("z", "a", "b", "ç"):
            path = self.root / folder / "page.png"
            path.parent.mkdir()
            Image.new("RGB", (80, 40), "red").save(path)
            paths.append(path)
        margins.make_sheets(paths, self.output)
        index = json.loads((self.output / "index.json").read_text(encoding="utf-8"))
        self.assertEqual(len(index), 8)
        self.assertEqual(index["0001"]["source"], str(paths[0].resolve()))
        self.assertEqual(index["0003"]["source"], str(paths[1].resolve()))
        self.assertEqual(index["0008"], {
            "sheet": "sheet-0002.png", "source": str(paths[-1].resolve()), "side": "right"
        })
        for key in ("0001", "0008"):
            with Image.open(self.output / index[key]["sheet"]) as sheet:
                self.assertEqual(sheet.getpixel((margins.WIDTH // 2, margins.LABEL)), (255, 0, 0))

    def test_invalid_width_and_existing_output(self):
        for width in (0, 51):
            with self.assertRaises(ValueError):
                margins.make_sheets([], self.output, width)
        with self.assertRaises(FileExistsError):
            margins.make_sheets([], self.root)

    def test_reject_multiple_frames(self):
        path = self.root / "book.tif"
        page = Image.new("RGB", (10, 10))
        page.save(path, save_all=True, append_images=[page])
        with self.assertRaisesRegex(ValueError, "single page"):
            margins.make_sheets([path], self.output)

    def test_16_bit_greyscale_preserves_contrast(self):
        page = Image.new("I;16", (100, 40), 12000)
        page.paste(Image.new("I;16", (50, 40), 30000), (50, 0))
        for side, expected in [("left", 46), ("right", 116)]:
            strip = margins.margin(page, side, 1)
            self.assertEqual(strip.size, (1, 40))
            self.assertAlmostEqual(strip.getpixel((0, 0))[0], expected, delta=1)

    def test_cli_applies_orientation_before_cropping(self):
        path = self.root / "page.png"
        page = Image.new("RGB", (40, 100), "red")
        page.paste("blue", (0, 50, 40, 100))
        exif = page.getexif()
        exif[274] = 6  # Rotate 90 degrees clockwise.
        page.save(path, exif=exif)
        output = self.root / "private" / "triage"
        with patch("sys.argv", ["margins", str(output), str(path), "--percent", "50"]):
            margins.main()
        with Image.open(output / "sheet-0001.png") as sheet:
            pixel = sheet.getpixel((margins.WIDTH // 2 + 24, margins.LABEL))
            self.assertEqual(pixel, (0, 0, 255))
