# Check parent bundles before classifying DigitArq items as paper only

[Follow-up with 20 cases and crop stress tests](../extended/README.md) · No consistent score improvement.

[Same-input comparison, including ties and regressions](../comparison/README.md)

Base `988d70c` · [Reviewed change](https://github.com/rafpato/genealogia-pt/compare/988d70c...1c321475a4fb63d86e81e996526af239fb9bf0ce) · [Local test log](checks.txt)

**Manual comparison.** Start at item 00079 below. Can you decide whether scans exist from this record alone?

| Input | Before · [module 02](https://github.com/TomasVSantos/genealogia-pt/blob/988d70c76affce492a0112f7336c3f7c3ffd13c2/metodo/02-territorio.md#L61-L62) and [module 09](https://github.com/TomasVSantos/genealogia-pt/blob/988d70c76affce492a0112f7336c3f7c3ffd13c2/metodo/09-bloqueios.md#L21) | After · [module 09](https://github.com/rafpato/genealogia-pt/blob/1c321475a4fb63d86e81e996526af239fb9bf0ce/metodo/09-bloqueios.md#L29-L42) |
| --- | --- | --- |
| Item shows no images | The table classifies this as «Só em papel». | Follow the parent link. Bundle 0285 lists 1,908 images. Check m1837–m1862 against the next opening at m1863. |
| Neither level shows images (synthetic control) | The same classification applies. | Log both checks and seek archive confirmation before claiming paper only. |

Pass if the route finds the bundle and keeps unread pages at catalogue level.

On 2026-12-30 I compared [item 00079](https://digitarq.arquivos.pt/documentDetails/b49221a95f0e47b1be7e5ca618e4c69b) with its [parent 0285](https://digitarq.arquivos.pt/documentDetails/402542d8a7694ddbb9229f64cae28918) at catalogue level (`catálogo`). The item has no attached images and the bundle lists 1,908. At `imagem` level I checked the 1865 opening on [m1837](https://digitarq.arquivos.pt/api/rdigital/dissemination?fileId=36564141) and the next opening on [m1863](https://digitarq.arquivos.pt/api/rdigital/dissemination?fileId=36564178). The range is a search aid. I did not transcribe every page.

**Assessment.** The item lists no images. Its parent lists 1,908. The next file starts at m1863, leaving m1837–m1862 to check. This is a manual walkthrough of the cited instructions. It measures neither user performance nor model accuracy.

Passed locally with Python 3.12:

- `python tools/check_hidden_text.py`
- `python -m unittest discover -s tests` (133 tests)
- `python tools/build.py`
- `python tools/gedcom.py exemplos/familia.json --check`
