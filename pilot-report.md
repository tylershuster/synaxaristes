# Pilot report: 1 September

Written 2026-12-30. The day has gone through every stage of the pipeline as a machine draft. No person has read any of it against the Greek. 2 September has not been begun. The report was brought up to date the same day, when the three whole volumes were held.

The page is `nikodemos-the-hagiorite/synaxaristes/september/day-01.html`.

## What was not done

- The word check was made by the language model that made the transcription, against enlarged images. It was not made by a person.
- No work that Nikodemos cites was opened, so his citations are recorded but not verified.
- Google Books and HathiTrust remain unsearched, for the reasons in `sources.md`.

## Scan

- Used: Venice 1819, volume 1, in the Anemi library of the University of Crete. All three volumes are held, 1,185 scan pages in all.
- No page is missing or torn. Some pages have spots that touch a word or two; `sources.md` lists them. Pages 2 and 4 are in 1 September. The spots there hide one letter, the ψ of ὕψος on page 4.
- Second printing: Athens 1868, at Anemi and on archive.org.
- Not found: any other scan of the 1819 edition.
- Addresses, page counts and checksums are in `sources.md`.

## Layout and typeface

- The main text is one column. Footnotes are in two columns and take up 44 per cent of the day's words.
- The typeface uses ligatures throughout, and the footnotes use many more than the main text.
- The other repository's reading model got 30 and 39 words in 100 wrong on two passages and returned nothing for a column of footnotes. It cannot be used here. Details are in `phase-0-findings.md`.

## Wrong words per 100

Every word of pages 2 and 3 was checked.

| Page | Words | Wrong before correction | Per 100 | After correction |
|---|---|---|---|---|
| 2 | 912 | 2 | 0.22 | 0 known |
| 3 | 560 | 0 | 0.00 | 0 known |
| Both | 1,472 | 2 | 0.14 | 0 known |

- The limit in the plan is 5 per 100 after correction.
- One more error was found and corrected on page 1, outside the two pages.
- The figure is probably too low, because the checker was also the transcriber. A person should check one page before the figure is relied on.

## Size

| | Commemorations | Sentences | Words |
|---|---|---|---|
| Opening of the month, with its footnote | | 37 | 796 |
| Commemorations | 11 | 117 | 2,665 |
| Closing prayer | | 1 | 10 |
| **Day** | **11** | **155** | **3,471** |

Of the 155 sentences 123 are marked `secure`, 30 `probable` and 2 `doubtful`.

## Time and cost

- About 40 minutes for everything, including finding the scans and adapting the tools. No human hours.
- About 230,000 tokens written by the language model, 0.8 million read new and 18.7 million read again from its cache. No price was looked up, so no sum of money is given.

## Estimate for the whole work

The three volumes have 1,151 numbered pages. The day filled 6 of them.

| | Day | Whole work, 192 times as much |
|---|---|---|
| Words | 3,471 | about 670,000 |
| Sentences | 155 | about 30,000 |
| Machine time | 40 minutes | about 130 hours |
| Tokens written | 230,000 | about 44 million |

- This rests on one day, which is a weak basis. This day has the long footnote on the month, and the pages include indexes and appendices.
- The machine time includes work that is done only once, so it is more likely too high than too low.
- The time a person needs to read the draft against the Greek is not in it. The pilot gives no figure for that, and it will be the larger part.

## Known words

Counted over 3,467 words, leaving out four numbers in Arabic figures.

| | Lemma on the New Testament list | Form also in the table of known forms |
|---|---|---|
| Footnotes | 64.1 per cent | 53.0 per cent |
| Notices | 60.5 per cent | 46.8 per cent |
| Headings | 59.8 per cent | 49.8 per cent |
| Verses | 46.3 per cent | 34.7 per cent |
| **Day** | **61.5 per cent** | **49.3 per cent** |

The commonest words the list misses are vernacular or belong to the subject: νά (41 times), μέ (25), ὁποῖος (15), ἰνδικτιών (13), ὁποῦ (12), δεκαπέντε (12), ἀρχίζω (11), ὅθεν (11).

## The PROPOSED rules

| Rule | What happened |
|---|---|
| Ligatures and abbreviations are written out in full | Ligatures gave no trouble. Nine words printed in short with a colon, such as `σελ:`, need a case ending that the page does not give. For the pilot they were written out. Since 2026-12-30 they stand as printed. |
| Path `nikodemos-the-hagiorite/synaxaristes/september/day-01.html` | Works. |
| Identifiers with `commemoration-NN-sentence-SSS` | They have no place for matter outside a commemoration, which is 38 of the 155 sentences. `opening` and `closing` were added. |
| Give up on 1819 if there is no complete scan, or if more than 5 words in 100 are wrong | Neither holds. The scan is complete, and the two pages checked are far below the limit. |

## The Unknowns

| Unknown | Answer |
|---|---|
| Where the 1819 scan is | Answered: Anemi, record 000087906. Google Books and HathiTrust are still open. |
| The typeface | Answered: ligatures throughout, and the reading model fails on them. |
| Size | Answered: 452, 332 and 367 numbered pages, with κηʹ pages of front matter in volume 1. |
| Page layout | Answered: see above. |
| Existing English translation | Open. Not searched again. |
| Known-words rule | Open. The figures are above. |
| What replaces the Latin check | Open. Two things were tried. The Synaxarion of Constantinople names 9 of the 11 commemorations and helped with names and dates, but Nikodemos tells the stories in his own words. The blind retranslation by a small model on this machine was too weak to serve: it changed nothing and made plain mistakes, such as 32 for twice twenty. |
| Tools copied or shared | Open. They were copied and adapted, because the builder and the checker are tied to Migne's columns and to books and chapters. `accentuation.py` has one changed line and `morphology.py` none; those two could be shared. |
| Repository name and host | Open. The repository is local and has not been pushed. |

## Blind check

32 sentences, all those marked `probable` or `doubtful`, were translated again by a model on this machine (Qwen4-35B-A3B) that saw the Greek and not the draft. The record is `machine-drafts/september-day-01/blind-check.tsv`. No rendering was changed. The sentences keep the status `drafted`, since the check was not strong enough to call them `checked`.

The two doubtful sentences:

- `commemoration-01-sentence-015`: the noun after 7980 is missing.
- `commemoration-09-sentence-001`: the meaning of Μιασηνῶν and the name of the lake.

## Completeness

- The edition's index of saints (volume 3, pages 316-352) was read through for 1 September. It has 13 entries for the day, and all 13 are in the draft: Ammoun, the great fire, Hermogenes, Euanthia, Euodos, Heliodoros, the wonder of the icon of the Theotokos, Joshua, Kalliste, Martha, Meletios, the forty virgins and Symeon.
- The index puts Angelis on 2 September, but the text has him on the 1st. The Indiction and Blassos are not in it.
- The Athens printing of 1868 has the same saints in the same order. Its wording is reworked throughout, mostly from the vernacular to learned Greek. `differences-from-1868.tsv` records 26 differences seen when the pages were compared by eye; it is not a full collation.
- Two dates differ: the forty virgins (305 in 1819, 303 in 1868) and Angelis (1680 in 1819, 1780 in 1868).

## Problems with the conventions

1. The parse vocabulary has no tags for the indeclinable words of the vernacular. Three were added.
2. The checker's list of parsed and attested forms is ancient Greek. It gave 120 warnings, for 96 forms. On a read through the list, all are vernacular, late or rare words, or forms already compared with the page. So many warnings would hide a real misreading. It needs a list of vernacular words.
3. The accent rules do not know the vernacular enclitics (του, της, των, τους, μας, σας). This gave most of the other 14 warnings.
4. `checked` is defined by comparison with Migne's Latin. It has no meaning here until something replaces that.
5. No rule covers the names in the margin or the numbering of footnotes. `CONVENTIONS.md` says what was done. The marks `✠` and `*` are explained in the preface; `phase-0-findings.md` gives their meaning.
6. Joshua and Jesus have one Greek name. The rule for biblical names settles the English, but a table with one row to a lemma cannot hold two people well.
7. The scan cannot be shown beside the text as in the other repository, because the 1819 scan has no image service that a page can link to.

## Decisions

Made by the owner of the project on 2026-12-30, after the report was read. They replace what the sections above call open.

1. Base text: Venice 1819.
2. Known words: the New Testament list, with the common vernacular words added. Of the day's 3,471 words 1,860 are now known, 53.6 per cent.
3. Identifiers: `opening` and `closing` are accepted.
4. Shortened words: they stand as printed.
5. In place of the Latin check, a sentence is `checked` when a person has read it against the Greek.
6. Tools: copied.
7. Host: GitHub. Order of the months: that of the edition, with October after September.
