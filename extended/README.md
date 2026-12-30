# Follow-up comparison · 20 synthetic cases

The [pilot](../comparison/README.md) gains did not repeat consistently. Do not pool the scores. The rubric, prompts and guide context changed.

| Cases | Fable 5.2 before → after | Opus 5.6 before → after |
| --- | --- | --- |
| [DigitArq](D.txt) | 10 → 9 or 10 | 10 → 10 |
| [Marginal notes](A.txt) | 10 → 10 | 10 → 10 |

Each cell is out of 10. Eight fresh sessions, one per model, version and topic. For D concatenate Portuguese modules 02 and 09 from 988d70c or 1c32147. For A concatenate 05 and 08 from 988d70c or 21a8462. Give only that guide and the relevant question file. Ask for one PT-PT line per case starting with its ID, without external material. The ten questions share context within each batch.

Two new sessions (Opus 5.6 and Fable 5.2) independently scored the [shuffled replies](blind.txt) against the [preset criteria](criteria), without the [key](key.json) (index, responding model, version). One point per case for the required decision and action. Length and other errors were not graded. [Scoring notes](ratings.txt).

Opus accepted all 80. Fable accepted 79. Only response 65 (updated D3, Fable) was disputed. It suggested checking the cover against the description but did not specify which identifiers to check beyond the year. Both raters accepted D7 response 54 despite an unnecessary reproduction suggestion, and A10 response 15 despite ambiguous wording. No consensus penalty was added. High baseline scores, related prompts, shared model families and a single run per condition limit inference. These results do not establish that the guides are equivalent or that either improves human accuracy.

## Crop stress test

Run [crops.py](crops.py) with Python 3.12 and Pillow 13 from a full fork clone. [Output](crops.txt) columns are percent per edge, threshold, targets visible to the test, distractors flagged and views including confirmation. Nine synthetic pages contain six target marks, two unrelated spots and one blank. A separate pixel test flags a page if either strip contains a value below the threshold. This is not a detection feature or a human reading study.

| Edge width | Targets at threshold 128 | Targets at threshold 230 | Views at 230 |
| --- | --- | --- | --- |
| 10% | 3/6 | 4/6 | 9 |
| 20% | 3/6 | 4/6 | 9 |
| 30% | 4/6 | 5/6 | 10 |
| 50% | 5/6 | 6/6 | 11 |

All settings flagged both distractors. At 20% the inner marks are outside the crop. At 50% the faint mark still fails the darker threshold. Direct inspection involves nine originals. The pilot's 26 vs 60 views assumed sparse, clearly visible edge marks. It is not a general time saving. Inspect the originals before drawing negative conclusions.
