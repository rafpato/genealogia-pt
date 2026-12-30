# Cross-check marriage references in baptism margins

[Follow-up with 20 cases and crop stress tests](../extended/README.md) · No consistent score improvement.

[Same-input comparison, including ties and regressions](../comparison/README.md)

Base `988d70c` · [Reviewed change](https://github.com/rafpato/genealogia-pt/compare/988d70c...21a8462a09a9e1ec4d755bbe9519865501f68ae8) · [Local test log](checks.txt)

**Manual comparison with synthetic inputs.** [Base module 05](https://github.com/TomasVSantos/genealogia-pt/blob/988d70c76affce492a0112f7336c3f7c3ffd13c2/metodo/05-prova.md#L44-L55) already asks whether two sources share an original. [The new procedure](https://github.com/rafpato/genealogia-pt/blob/21a8462a09a9e1ec4d755bbe9519865501f68ae8/metodo/05-prova.md#L121-L135) specifies what to compare before treating the notes as pointers to one act.

Keep the marriage entry number and registration year identical in both notes. Change only the field indicated in each row.

| Pair of baptism notes | Before · general rule | After · next action |
| --- | --- | --- |
| Same ceremony date, second office unreadable | Identity needs independent support. | Keep the match hypothetical. Reread the missing office. |
| Same office, different ceremony dates | Investigate conflicting evidence. | Preserve both dates and check that neither is the annotation date. |
| Office and ceremony date both match | A common source counts once. | Apply the privacy rules, then retrieve one marriage entry and check both spouses against the baptisms. |

Pass if the incomplete and conflicting pairs stay open and the complete pair yields one lookup, never two independent proofs.

**Assessment.** An unreadable office leaves a hypothesis, conflicting dates require review, and a complete match leads to one marriage entry. This is a manual walkthrough of the cited instructions. It measures neither user performance nor model accuracy.

Passed locally with Python 3.12:

- `python tools/check_hidden_text.py`
- `python -m unittest discover -s tests` (133 tests)
- `python tools/build.py`
- `python tools/gedcom.py exemplos/familia.json --check`
