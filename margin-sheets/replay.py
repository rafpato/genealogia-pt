"""Run from the fork root with a new output directory as the sole argument."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageChops

HEAD = "d5aa9a0d70c45c2d25078c80f1afb610a504d34e"
PROTO = "935aa8f7c35dbbe87497336ce66a59e7d5b7c046"
out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=False)
with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    pages = []
    for folder, x in zip(("z", "a", "b", "ç"), (20, 220, None, 420)):
        path = root / folder / "page.png"
        path.parent.mkdir()
        image = Image.new("L", (500, 700), 255)
        if x is not None:
            image.paste(0, (x, 200, x + 60, 240))
        image.save(path)
        pages.append(path)
    levels = []
    for value in (12000, 30000):
        path = root / f"{value}.png"
        Image.new("I;16", (100, 40), value).save(path)
        levels.append(path)
    data = {}
    for revision in (PROTO, HEAD):
        script = root / "margins.py"
        script.write_bytes(subprocess.check_output(["git", "show", revision + ":tools/margins.py"]))
        grey = root / revision
        subprocess.run([sys.executable, script, grey, *levels], check=True)
        with Image.open(grey / "sheet-0001.png") as sheet:
            data[revision] = [sheet.getpixel((x, 30))[0] for x in (110, 550)]
    assert data[PROTO] == [255, 255] and data[HEAD] == [46, 116], data
    run = root / "result"
    subprocess.run([sys.executable, script, run, *pages], check=True)
    index = json.loads((run / "index.json").read_text(encoding="utf-8"))
    assert len(index) == 8 and len(list(run.glob("*.png"))) == 2
    marked = []
    for i in range(8):
        key = f"{i+1:04}"
        entry = index[key]
        path = pages[i // 2]
        assert entry == dict(source=str(path.resolve()), side=("left", "right")[i % 2],
                             sheet=f"sheet-{i//6+1:04}.png")
        entry["source"] = path.relative_to(root).as_posix()
        with Image.open(run / entry["sheet"]) as sheet, Image.open(path) as page:
            x = 220 * (i % 6) + 60
            edge = 400 if i % 2 else 0
            crop = sheet.crop((x, 30, x+100, 730)).convert("L")
            assert ImageChops.difference(crop, page.crop((edge, 0, edge+100, 700))).getbbox() is None
            if crop.getextrema()[0] == 0:
                marked.append(key)
    assert marked == ["0001", "0008"]
    for path in run.glob("*.png"):
        (out / path.name).write_bytes(path.read_bytes())
    (out / "results.json").write_text(json.dumps(dict(grey=data, marked=marked, strips=index),
                                                indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
    print("PASS: 8/8 mappings and pixel comparisons, marks", marked, "grey", data)
