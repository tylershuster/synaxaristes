# Phase 0 findings

From pages 1-6 of volume 1 of the Venice edition of 1819, in the scan of the Anemi library. The meaning of the marks and the two lists at the end were added when the whole volumes were held.

## Layout

- The main text is one wide column. The footnotes are in two columns under a rule and run on from page to page.
- Footnotes are numbered (1), (2), (3) afresh on each page.
- A page has a running head (`ΕΙΣ ΤΗΝ Αʹ. ΤΟΥ ΣΕΠΤΕΜΒΡΙΟΥ.`), a page number and a catchword. Page 1 has the signature `Τόμ. Αʹ. 1`.
- A commemoration has a heading, then verses, then, for most, a notice. The verses are indented and each line opens with `„`.
- The names of the saints stand in the outer margin beside the headings and verses. Heliodoros and Blassos, who are only named in a notice, stand beside it. Four names have an asterisk: these two, Meletios and Angelis.
- `✠` and `*` stand before some headings, verses and notices. Nikodemos explains them in his preface, volume 1, pages ιζʹ-ιηʹ. He worked from the printed Menaia, an earlier printed Synaxaristes and a manuscript Synaxaristes.

| Mark | On a saint | On a notice | On verses |
|---|---|---|---|
| `*` | in neither the Menaia nor the printed Synaxaristes | in neither of them | not in the Menaia, supplied from the manuscript |
| `✠` | | in both, but incomplete, and filled out from the manuscript | composed by Nikodemos |

## Lists in the edition

- Volume 3, pages 316-352: all the saints in alphabetical order, each with month and day. A day can be checked against it.
- Volume 3, page 367: the chief misprints, 19 in volume 1 and 2 in volume 2. The first is on page 18, so none is on 1 September.

## Typeface

- The main face uses ligatures for καί, ου and στ throughout, and others for σσ, υἱ, σθ, σχ, αι and ει.
- The footnote face is an older cursive with many more: την, εν, ευ, χρ, ρι, λλ, σπ, συν, τα, το, ει and ου among them. It scarcely tells a grave accent from an acute.
- A raised point and a full stop often look alike. A colon marks both a pause and a shortened word.
- The breathing and accent of a capital are set after the letter.

## Condition of the pages

- Page 1 has an owner's inscription, a library stamp, and a smudge at the right edge of the footnotes. One word there is blotted (γεννοῦνται).
- Page 2 has ink blots on lines 9-11. The words can be read.
- Page 3 has a broken letter in γένῃ.

## The reading model

`tools/transcribe_page.py` of the other repository was not run as it stands, since it is tied to Migne's columns and puts the project's name in its requests. Its reading model, CLLG Qwen3VL-8B, was run on images cut from these pages.

| Part | Words | Wrong per 100 | Wrong per 100, accents ignored | Seconds |
|---|---|---|---|---|
| Page 5, main text | 398 | 30.15 | 27.39 | 220 |
| Page 3, main text | 535 | 39.25 | 38.13 | 281 |
| Page 1, left column of the footnotes | | no answer | no answer | 138 |

It misreads the ligatures for ου and στ and the letter κ throughout. It cannot be used for this typeface. The pilot's transcription was read from enlarged images by the language model that did the rest of the work. The table counts against that transcription.
