> English working edition. The Portuguese original in `metodo/` is the source of truth; this
> page keeps the same rules in a shorter form.

# 04 · Palaeography

Reading an old entry is not deciphering loose letters: it is recognising a formula repeated for three
centuries. Whoever knows what the priest was about to write next reads much faster than whoever guesses
word by word.

## The shape of the entries

### Baptism (17th–20th centuries)

```
[date]         On the ... day of the month of ... of the year ...
[celebrant]    in this parish of ..., diocese of ..., by me undersigned
[child]        I solemnly baptised a boy (or girl) whom I named ...
[birth]        born on the ... son (or daughter) of ...
[parents]      legitimate son of [father], native of ..., and of [mother], native of ...
[grandparents] grandson on the paternal side of ... and ..., and on the maternal of ... and ...
[residence]    living in ..., parish of ...
[godparents]   godparents were ... and ..., and witnesses ...
```

For a foundling the formula changes: exposure date, description of the bundle and clothing, the note
with the name, and "not being able to declare".

### Marriage

Date and place, celebrant, the couple with parentage and birthplace of each, **status** (single, widowed
— with the deceased spouse's name), the **impediment dispensation** if any, witnesses, sometimes ages.
The most profitable of the three: it names **four** people of the previous generation.

### Death

Date of death and burial, name, status, age, parentage (not always), cause, the sacraments, the grave,
and who paid for masses. Age is often approximate: "aged sixty years, more or less".

## Letter confusions

| Confusion | Example | How to decide |
| --- | --- | --- |
| long `s` with `f` | `seu filho` | The long s has no crossbar; f does. |
| `s` with `z` | `Roiz` / `Rois` | The old z has a tail; final s does not. |
| `u` with `n` | `Manuel` / `Mauuel` | Position and stroke count. |
| `m` with `ni`, `in` | `António` / `Antomio` | `m` has three strokes. |
| `r` with `s` | `Maria` / `Masia` | `r` has a loop. |
| `t` with `l` | `legítimo` / `tegítimo` | `t` has a crossbar. |
| `g` with `q` | `Gonçalo` / `Qoncalo` | `g` descends below the line. |

Then the signs: a tilde abbreviates a nasal (`que`, `nao`); a stroke over a word abbreviates it
(`dito`); ecclesiastical abbreviations become invisible with use (`S.to` = Santo, `R.te` = Reverendo).

## Numbers and dates

- Years in Arabic numerals from the 16th century, but `1` looks like `l` and `7` often has a bar.
- Months written out, or abbreviated: `7bro` = September, **`8bro` = October**, `9bro` = November, `10bro` and `Xbro` = December. `7bro` is September, not July, because these numbers come from the Latin names of the months.
- Ages: "aged forty-five years" or "de 45 annos". Approximate unless it says "completos".

A check that saves years of error: **confirm the year against the book's date range and the neighbouring
entries**. A `1` read as `4` produces a person living to 130.

## Calendars

Portugal adopted the Gregorian calendar in **1582**: 4 October was followed by 15 October. Before that,
dates are Julian. Do not "correct" the document's date; record it as written and, if needed, note the
conversion separately.

## Three passes, not one

1. **Structure** — where the entry starts and ends, which is the margin, which is the body. Find dates
   and given names; ignore the rest.
2. **Formulas** — read the predictable words. They give the skeleton and tell you how many names to
   expect.
3. **Doubts** — only now, only in the gaps. Magnify, raise contrast, compare the same word on another
   line.

If an entry is hopeless, read the **next one**. The same scribe, the same day, repeats the formulas with
different names.

## How to transcribe

- **Keep the original spelling.**
- **Do not complete words.** If it says `Ant.o`, write `Ant.o`.
- **Mark the gaps**: `[...]` unreadable; `[ilegível: 3 words]` when you know the size; `[?]` for a doubt;
  `[sic]` when the document contradicts itself.
- **Separate margin from body.** Margin notes are later additions and have a different value.
- **Note fólio and side**: `fl. 12` or `fl. 12v`. Never "viewer page 7".
- **Do not correct names** to make them searchable. The corrected form goes in a "normalised" field.

## Asking an assistant to read

1. One image, one entry.
2. Ask for structure first, without transcribing.
3. Then line by line, numbered.
4. Ask for per-word confidence in a table — the instruction that most improves quality:

   > For each doubtful word give three columns: your reading, a possible alternative, and confidence
   > (high/medium/low). If you cannot read it, write `[ilegível]` and do not invent.

5. Forbid normalisation: "do not correct names, do not add accents, do not expand abbreviations".
6. Ask for the list of what cannot be concluded.

What does not work: asking the model to "find" the entry in databases it cannot open; accepting a
transcription without the image; asking for a modern-Portuguese version and using that as the document.

Honest quality note: on modern print and typed indexes, a good vision model gets nearly everything. On
18th-century manuscript it helps with letters and formulas but **often gets personal names wrong**. It
proposes, you confirm.

## When one word decides parentage

If the choice is between «filho» (son) and «afilhado» (godson), try two independent
readings. Use people or, with permission from whoever controls sharing rights, separate agents.

1. Apply the [privacy rules](08-privacidade.md) first. If living people are involved or
   sharing rights are unclear, work locally on your own. Give each reader read-only access
   to the authorised extract with neighbouring lines. Exclude the tree, previous chats,
   other files and network access. Even with browsing disabled, an agent using a remote
   model sends the extract off the computer.
2. Withhold the hypothesis and the other answer. Ask each reader for a literal transcription,
   uncertain letters and a sample from the same hand supporting the reading. Save both versions before comparing.
3. Ask a reviewer to challenge the preferred reading. Where would the initial «a» fit?
   Does the word end in «-o» or «-ado»? Record the strongest objection and revoke access.

Return to the full page and check who is the godfather and who is the father. Two readers
of the same image still have one source. Two readings by the same model can repeat the same error. If doubt remains, mark it in the transcription
and leave parentage open. Whoever signs the conclusion decides.

## Latin

| Latin | English |
| --- | --- |
| `die ... mensis ... anni ...` | on the ... day of the month of ... |
| `baptizavi ... infantem` | I baptised the child |
| `cui impositum est nomen` | to whom the name was given |
| `natus (nata) die ...` | born on the day |
| `filius (filia) legitimus` | legitimate son (daughter) |
| `ex ... et ...` | of ... and ... |
| `patrini` | godparents |
| `levaverunt de sacro fonte` | lifted from the font |
| `vidua (viduus)` | widow (widower) |
| `obiit` / `sepultus est` | died / was buried |

In Latin, names appear in the genitive (`filius Joannis` = son of João). Do not mistake the genitive for
a surname.

## A real example, read and annotated

From the [Oleiros case](../../casos/oleiros.md), entry no. 2, fólio 1 verso, 1900 baptism book:

> "[...] on the fifteenth day of January of one thousand nine hundred [...], I solemnly baptised a boy
> whom I named **João**, born on the twenty-sixth of November of one thousand eight hundred and
> ninety-nine, son of a single mother, **Anna de Jesus**, day labourer, native and living in the hamlet
> of **Valle dos Pinheiros**, of this parish [...]."

What this supports: born 26/11/1899, baptised 15/01/1900, mother Anna de Jesus, living in Vale dos
Pinheiros. What it does **not** support: who the father was, which surname João used as an adult, whether
he survived. The margin ("Valle dos Pinheiros") is another hand and is the key distinguishing this João
from the other two baptised that month.

Note three things: `Anna` kept its double n, `Valle` kept its spelling, and omissions are marked. Writing
"Ana de Jesus, of Vale de Pinheiros" would have produced a prettier and less true text.
