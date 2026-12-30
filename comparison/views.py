"""Run from a full fork clone with Pillow. Count views, not elapsed time."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image

with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    tool = root / "margins.py"
    tool.write_bytes(subprocess.check_output(["git", "show", "d5aa9a0:tools/margins.py"]))
    for count in (6, 40, 60):
        paths = []
        targets = {i * 60 // count for i in range(count)}
        for i in range(60):
            page = Image.new("L", (1000, 1400), 255)
            page.paste(0, (400, 300, 600, 900))
            if i in targets:
                x = 840 if i % 3 else 40
                page.paste(0, (x, 400, x+80, 460))
            path = root / f"{i}.png"
            page.save(path)
            paths.append(path)
        out = root / str(count)
        subprocess.run([sys.executable, tool, out, *paths], check=True)
        index = json.loads((out / "index.json").read_text())
        found = set()
        sheets = list(out.glob("*.png"))
        for sheet in sheets:
            with Image.open(sheet) as im:
                for col in range(6):
                    crop = im.crop((col*220, 30, (col+1)*220, 870))
                    if crop.convert("L").getextrema()[0] < 128:
                        key = f"{(int(sheet.stem.split('-')[1])-1)*6+col+1:04}"
                        found.add(int(Path(index[key]["source"]).stem))
        assert found == targets
        print(f"targets={count} recovered={len(found)} baseline={len(paths)} sheets={len(sheets)} confirmations={len(found)} total={len(sheets)+len(found)}")
