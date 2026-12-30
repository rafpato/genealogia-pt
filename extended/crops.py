"""Synthetic crop sensitivity. Run in the full fork clone with Pillow."""
from PIL import Image
import tempfile, subprocess, sys
from pathlib import Path
with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    script = root / 'tool.py'
    script.write_bytes(subprocess.check_output(['git','show','d5aa9a0:tools/margins.py']))
    paths = []
    for i, (x, grey) in enumerate([(30,0),(900,0),(240,0),(470,0),(40,200),(910,90),(30,0),(880,0),(None,0)]):
        page = Image.new("L",(1000,1400),255)
        if x is not None:
            page.paste(grey,(x,100,x+30,140))
        path = root / f"{i}.png"
        page.save(path)
        paths.append(path)
    # First six are targets. Pages 7 and 8 contain distractors. Last page blank.
    for width in (10,20,30,50):
        out = root / str(width)
        subprocess.run([sys.executable,script,out,*paths,"--percent",str(width)],check=True)
        for threshold in (128,230):
            seen = set()
            for n in range(3):
                with Image.open(out/f"sheet-{n+1:04}.png") as sheet:
                    for col in range(6):
                        if sheet.crop((220*col,30,220*(col+1),870)).convert("L").getextrema()[0]<threshold:
                            seen.add(n*3+col//2)
            print(width,threshold,len(seen & set(range(6))),len(seen-{0,1,2,3,4,5}),3+len(seen))
