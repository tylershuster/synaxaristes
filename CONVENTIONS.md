# Conventions

The rules of this repository. The model is `CONVENTIONS.md` of `Writings-of-the-Greek-Fathers`; its rules hold here unless this file says otherwise. A rule marked PROPOSED has been followed for the pilot and waits for a decision; `pilot-report.md` says what happened when it was followed.

## Text

- The base text is the edition of Venice, 1819 (decided 2026-12-30), as printed: its spelling, accents, breathings and punctuation. A misprint is kept, and a `textual` note names it. The edition's own list of misprints (volume 3, page 367) is checked for each day.
- PROPOSED: a ligature or an abbreviation is written out in full letters. This is stated here and is not marked in the text, except that a word printed in short with a colon, such as `σελ:`, also has a `textual` note, because its case ending is supplied.
- The breathing and accent of a capital, which the edition sets after the letter, are written on the letter. An enclitic or article set tight against the next word is written apart. A word divided at the end of a line is joined.
- Numbers in Greek letters are kept as numbers and end in the sign `ʹ`.
- The marks `✠` and `*`, and the mark `„` before a quotation, are kept. `phase-0-findings.md` gives the meaning of the first two. The mark `„` that only opens a line of verse is not.
- Where the page is unclear and the Athens printing of 1868 has the word, its form is taken and a `textual` note says so. Where the page is clear, its own form is kept. Differences go in `differences-from-1868.tsv` and never into the text.
- Greek is Unicode NFC, polytonic.

## Units and identifiers

- One day is one file. PROPOSED path: `nikodemos-the-hagiorite/synaxaristes/MONTH/day-DD.html`.
- PROPOSED identifier: `nikodemos-synaxaristes-MONTH-day-DD-commemoration-NN-sentence-SSS`.
- Matter before the first commemoration is the unit `opening`, and matter after the last is the unit `closing`. Both take the place of `commemoration-NN`. This was added for the pilot.
- A commemoration begins at each heading that names a saint, a feast or an event.
- Within a commemoration the sentences are numbered in reading order. The sentences of a footnote stand directly after the sentence that calls it and carry `data-footnote-of` with its identifier.
- `data-part` is `heading`, `verses`, `notice`, `footnote` or `prayer`.
- `data-venice-1819="VOLUME:PAGE"` gives the page where the sentence begins. A footnote adds `-left` or `-right`, since only the footnotes are set in columns.
- A set of verses is one sentence. Its lines are divided by `br`, in the Greek and in the English alike.
- A saint's name in the outer margin stands before the sentence it is set beside, in `p.margin`.

## Annotation

- For the pilot every word carries a lemma, a parse and a gloss. The known-words rule is open.
- The parse vocabulary is that of the other repository, with three tags added for the vernacular: `participle-present-active-indeclinable` (βλέπωντας), `pronoun-indeclinable` (ὁποῦ) and `adjective-indeclinable` (κάθε).
- The lemma of a vernacular word is its vernacular headword.

## Translation

- English, close and literal. Verses are translated line for line in prose.
- Names, scripture, supplied words, note types, statuses and confidences follow the other repository. The note type `latin` is not used.
- A sentence is `checked` only after a second pass that does not depend on the first. A sentence is `revised` or `final` only after a person has read it against the Greek.

## Paths and names

- No abbreviations in code, paths, identifiers or attribute names.
- No page image is committed.
- Licence: CC0.
