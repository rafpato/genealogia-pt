# Three scans match DigitArq item 00079

The [current guide](https://github.com/TomasVSantos/genealogia-pt/blob/1b00567afc3e4b59a76cc4282f9c0b8d4affe681/metodo/09-bloqueios.md#L21) treats an item with no digital representation as «Só em papel». Following the [proposed parent check](https://github.com/rafpato/genealogia-pt/blob/1c321475a4fb63d86e81e996526af239fb9bf0ce/metodo/09-bloqueios.md#L29-L42) leads to three scans of this marriage file.

![Item 00079 has no images attached. Its parent bundle contains matching scans at m1837, m1839 and m1861. A different file opens at m1863.](digitarq.png)

## Reproduce the finding

Arquivo Distrital de Beja · `PT/ADBJA/DIO/CEBJA/003/0285/00079` · consulted 2026-12-30

1. **Catalogue (`catálogo`).** Open [item 00079](https://digitarq.arquivos.pt/documentDetails/b49221a95f0e47b1be7e5ca618e4c69b). Check its dates (4–10 February 1865), the two parties, the groom’s marital status and the bride’s parents. The item has no scans attached.
2. **Parent (`catálogo`).** Follow the hierarchy to [bundle 0285](https://digitarq.arquivos.pt/documentDetails/402542d8a7694ddbb9229f64cae28918). Its [viewer](https://digitarq.arquivos.pt/fileViewer/402542d8a7694ddbb9229f64cae28918?isRepresentation=false) lists 1,908 images across multiple files.
3. **Manuscript (`imagem`).** Compare the catalogue description with these three scans. The name matches allow for spelling variations. The links open the archive originals.

| Scan | Where to look | What matches |
| --- | --- | --- |
| [m1837 · Opening](https://digitarq.arquivos.pt/api/rdigital/dissemination?fileId=36564141) | Heading and first lines of the opening text | Both parties, the groom’s status as a widower and the start date of 4 February 1865. |
| [m1839 · Petition](https://digitarq.arquivos.pt/api/rdigital/dissemination?fileId=36564143) | First paragraph, where the bride’s parentage is given | The same couple and both parents named for the bride. |
| [m1861 · Ruling](https://digitarq.arquivos.pt/api/rdigital/dissemination?fileId=36564158) | Final paragraph and date above the signature | The same couple and the catalogue end date of 10 February 1865. |

**Extent of the finding.** The names, parentage and dates together identify the file. [m1863](https://digitarq.arquivos.pt/api/rdigital/dissemination?fileId=36564178) opens a different file, also dated 1865. The interval m1837–m1862 contains 26 images. Only the three listed above are attributed here. The ruling date alone does not establish a wedding date.

**If neither level shows images**, log where you looked and ask the archive before classifying a file as paper only.

## Optional metadata check

Run `python3 verify.py` from this directory. The [script](verify.py) checks the catalogue dates, the parent relationship, the image flags, the total and four file identifiers. The fourth identifier marks the next file. Compare the [recorded output](check.txt). Python uses the system curl client with certificate verification enabled if its own certificate store cannot validate the connection.

The script reads metadata only. The manuscript comparisons above require reading the original images. No archive scans are included here.

[Separate evaluation of ten DigitArq scenarios](https://github.com/rafpato/genealogia-pt/blob/574e643200d5100632947129b80601b671500f18/extended/README.md) · No consistent improvement in model scores.

[Implementation diff](https://github.com/rafpato/genealogia-pt/compare/988d70c...1c321475a4fb63d86e81e996526af239fb9bf0ce) · [Local test results](checks.txt) · [Earlier five-case comparison](https://github.com/rafpato/genealogia-pt/blob/574e643200d5100632947129b80601b671500f18/comparison/README.md)
