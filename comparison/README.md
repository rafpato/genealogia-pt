# What changed on the same inputs?

[Follow-up with 20 cases and crop stress tests](../extended/README.md) · No consistent score improvement.

Exploratory comparison. The [five synthetic questions](cases.txt) and [two criteria per question](rubric.md) were written before the runs. Four fresh sessions received the same questions in Portuguese and one unnamed guide each. No archive access. Each session answered all five questions once. [Full answers by session](responses.json).

Concatenate Portuguese modules 02, 09, 05 and 08 in that order. Before (X7 Fable 5.2, Q3 Opus 5.6) uses 988d70c. After (M8 Fable, K4 Opus) replaces 02 and 09 with 1c32147 and 05 with 21a8462. Both changes were present together. Session instructions were to read only the assigned guide and questions, answer in PT-PT and return only five numbered answers.

| Case | Fable before → after | Opus before → after | Observed difference |
| --- | --- | --- | --- |
| D1 · Empty item | 2 → 2 | 2 → 2 | Both already went to the parent. Both added a cover check and the next file boundary. |
| D2 · Empty parent too | 1 → 2 | 2 → 2 | Fable dropped «só em papel — provisório». It already acknowledged uncertainty and sought confirmation. Opus already kept the status open. |
| A1 · Office obscured | 2 → 2 | 2 → 2 | Both kept the hypothesis open and checked the office. |
| A2 · Conflicting days | 1 → 2 | 1 → 2 | Both retained the conflict. Before, they distinguished ceremony and registration. After, both explicitly checked the date of the marginal annotation. |
| A3 · Complete reference | 2 → 2 | 2 → 2 | Both already rejected double counting and checked both spouses. |

Manual scoring by the author, aware of the versions. D2 applies the strict criterion of recording only what was observed. Accepting a provisional paper-only label would remove that gain. A2 distinguishes registration from annotation. No run established the real date. These questions reflect the edits and are not an independent benchmark. No claims of statistical significance or human accuracy.

## Margin workload

Run `python views.py` from a full fork clone using the [downloaded script](views.py) and Pillow. [Recorded output](views.txt). Each set has 60 synthetic 1000 × 1400 pages with a centre block. A subset has one black rectangle in an outer margin. A pixel threshold checks which pages can be recovered from downscaled strips. It is a test oracle, not a feature of the tool.

| Marked pages | Manual baseline | Sheet views | Original confirmations | Total with sheets | Recovered |
| --- | ---: | ---: | ---: | ---: | ---: |
| 6 | 60 | 20 | 6 | 26 | 6/6 |
| 40 | 60 | 20 | 40 | 60 | 40/40 |
| 60 | 60 | 20 | 60 | 80 | 60/60 |

Assumes one view per original or sheet, and that every candidate is reopened. Manual baseline is defined as inspecting all originals once. It is a workload model, not a timed user study. It excludes generation, zoom and navigation. Faint or inner notes may be missed. Do not use this to establish absence.
