# Generate local contact sheets for manuscript margins

[Follow-up with 20 cases and crop stress tests](../extended/README.md) · No consistent score improvement.

[Same-input comparison, including ties and regressions](../comparison/README.md)

Base `988d70c` · [Reviewed change](https://github.com/rafpato/genealogia-pt/compare/988d70c...d5aa9a0d70c45c2d25078c80f1afb610a504d34e) · [Local test log](checks.txt)

**Run the six margin tests** in a fresh, full clone of [the fork](https://github.com/rafpato/genealogia-pt) with a Python 3.12 virtual environment active. The tests live on the implementation commit. The evidence branch contains only the reports and replay files.

```sh
git switch --detach d5aa9a0d70c45c2d25078c80f1afb610a504d34e
python -m pip install -r requirements-dev.txt Pillow==13.0.0
python -m unittest discover -s tests -p test_margins.py -v
```

| Synthetic input | Before | After · [regression tests](https://github.com/rafpato/genealogia-pt/blob/d5aa9a0d70c45c2d25078c80f1afb610a504d34e/tests/test_margins.py) |
| --- | --- | --- |
| Four pages with identical basenames, two edge marks, one centre mark and one blank page | [Upstream](https://github.com/TomasVSantos/genealogia-pt/tree/988d70c76affce492a0112f7336c3f7c3ffd13c2/tools) has no margin sheet generator. Check the original pages individually. | Two sheets, eight strips. All eight map to the expected page and side. Only 0001 (first page, left) and 0008 (last page, right) contain black pixels below the label. |
| Two 16-bit grey levels, 12000 and 30000 | [First fork prototype](https://github.com/rafpato/genealogia-pt/blob/935aa8f7c35dbbe87497336ce66a59e7d5b7c046/tools/margins.py#L16) rendered both as 255 (white). | Measured 46 and 116 on the 8-bit scale. |

The centre mark deliberately falls outside the crop. Reopen the original for confirmation. This tests traceability and contrast, not reading speed or handwriting recognition.

### Replay the synthetic comparison

In a full clone of the fork containing both revisions, with Python 3.12 and Pillow 13.0.0, run the following from the repository root. Use a new output directory. The script runs the two pinned copies of the tool in temporary directories.

```sh
git show 0bc8ea1c97b71cab8eaeff43954c785a867fa40f:margin-sheets/replay.py | python - private/replay
```

The test uses 500 × 700 px pages in order z, a, b, ç with the same basename. At 20% each source strip is 100 × 700 px. These strips fit at native size. Larger strips are downscaled to fit 216 × 840 px, so pixel equality does not generalise to them. For this fixture the script checks every pixel against the original edge, excluding the label and padding. It replaces temporary paths with relative fixture paths in the published index.

| Page | Original | Left | Right |
| --- | --- | --- | --- |
| z | Left mark | 0001 marked | 0002 clear |
| a | Centre mark | 0003 clear | 0004 clear |
| b | Blank | 0005 clear | 0006 clear |
| ç | Right mark | 0007 clear | 0008 marked |

[Measurements and index](output/results.json) · [Replay script](replay.py)

![Sheet 1, mark on strip 0001](output/sheet-0001.png)
![Sheet 2, mark on strip 0008](output/sheet-0002.png)

Passed locally with Python 3.12:

- `python tools/check_hidden_text.py`
- `python -m unittest discover -s tests` (139 tests)
- `python tools/build.py`
- `python tools/gedcom.py exemplos/familia.json --check`
