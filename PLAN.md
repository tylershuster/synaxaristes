# Plan

A transcription and English translation of the *Synaxaristes of the Twelve Months
of the Year* of Nikodemos the Hagiorite, from the first edition (Venice, 1819,
three volumes). The whole work is in scope: verses, notices, and Nikodemos's
footnotes.

This file is the task document. A language model working in this repository
follows it from the top. Where it says PROPOSED, the rule has not been confirmed
by the person who owns the project: follow it for the pilot and list it in the
pilot report for a decision. Where something is listed under Unknowns, find it
out or ask. Do not assume.

## Start here

Take **1 September** of the 1819 edition through every stage of the pipeline
below, then stop and write the pilot report. Do not go on to 2 September.

1 September is the first day of the work (volume 1 covers September to
December). The front matter printed before it is left for later.

## Decisions already made

- Base text: Venice 1819, as printed. Try it first; the 1868 printings are the
  fallback (see Fallback).
- Target language: English, for everything on the page.
- Rules carried over from `Writings-of-the-Greek-Fathers`, whose
  `CONVENTIONS.md` is the model for this repository's: close and literal
  register; Greek-leaning name forms, with biblical names from the chosen Bibles
  and names fixed in English usage kept; scripture matched to Brenton's
  Septuagint and the King James Version only where quoted verbatim; no
  abbreviations in code, paths, identifiers, or attribute names; licence CC0.
- Roles as in that repository: the model transcribes, annotates, drafts, and
  checks, and records its reasoning; its output is published as a machine draft;
  a sentence is `revised` or `final` only after a person has read it against the
  Greek.
- This is a separate repository.

## Unknowns

- **Where the 1819 scan is, and how good it is.** A 2013 blog post
  (greekdownloads.wordpress.com/2013/02/14/420/) links the three volumes through
  a search of the Anemi library (anemi.lib.uoc.gr). No stable record address,
  page count, or resolution has been confirmed. Google Books and HathiTrust have
  not been checked.
- **The 1819 typeface.** Greek printed in Venice at this date may use ligatures
  and abbreviations (for example for ου, στ, καί). Whether this edition does, and
  whether the reading models handle them, is untested.
- **Size.** No page or word count for the 1819 edition. For scale only: the
  Athens 1868 printing is 508 + 431 pages in two volumes.
- **Page layout.** Columns per page, where footnotes sit, and how verses are set
  have not been looked at.
- **Existing English translation.** A web search found none. That search was not
  exhaustive.
- **Known-words rule.** The other repository treats New Testament lemmas
  occurring 50 times or more as known. The notices here are in the vernacular
  Greek of about 1800 and the verses in learned Byzantine Greek, so that list
  fits poorly. No replacement has been chosen.
- **What replaces the Latin check.** Migne prints a Latin version beside the
  Greek; this work has none.
- **Whether the tools are copied from the other repository or shared with it.**
- **Repository name and host.**

## Phase 0: before the pilot

1. Find every public scan of the 1819 edition. Record each in `sources.md`:
   address, holding library, volumes present, page count, image resolution,
   missing or damaged pages.
2. Download the best copy of volume 1 into `scans/` (ignored by git). Record
   checksums.
3. Find the scan pages that carry 1 September. Record the mapping of scan page to
   printed page in `pages.tsv`.
4. Look at those pages and write down the layout and the typeface's ligatures and
   abbreviations in `phase-0-findings.md`.
5. Find the same day in the Athens 1868 printing (Anemi, two volumes) and record
   it in `sources.md` as the second printing.

## Pipeline for one day

1. **Transcribe.** Read the page image. Use `tools/transcribe_page.py` from the
   other repository if its models can read this typeface; say in the findings
   whether they can. Keep the printed orthography, accents, and breathings.
   PROPOSED: a ligature or abbreviation is written out in full letters, and the
   convention is stated once in `CONVENTIONS.md`.
2. **Compare with the second printing.** The 1868 printings are reworked, so a
   difference is not an error in either. Where the 1819 image is unclear and 1868
   has an attested form, take it and add a `textual` note. Where the 1819 image
   clearly shows its own form, keep it. Record substantive differences (added or
   dropped saints, changed wording) in `differences-from-1868.tsv`; do not merge
   them into the text.
3. **Measure.** Hand-check every word of two pages against the image at full
   resolution and report wrong words per 100.
4. **Structure.** Divide the day into commemorations. Within each: heading,
   verses, notice, footnotes. Footnotes are attached to the sentence that calls
   them.
5. **Segment.** Split notices and footnotes into sentences. PROPOSED paths and
   identifiers:
   `nikodemos-the-hagiorite/synaxaristes/september/day-01.html`;
   `nikodemos-synaxaristes-september-day-01-commemoration-01-sentence-001`;
   each sentence carries `data-venice-1819="VOLUME:PAGE"` (with the column, if
   the page has columns).
6. **Identify sources.** Where Nikodemos names a source in a footnote, record it.
   Where a notice matches the Synaxarion of Constantinople (Delehaye, 1902),
   cite the column.
7. **Annotate.** A lemma for every word; parse and gloss for every word not on
   the known list. For the pilot, annotate every word and count how many the New
   Testament list would have covered, so the known-words question can be decided
   on a number.
8. **Draft.** Translate sentence by sentence with reasoning, alternatives
   rejected, and a confidence mark. Verses are translated line for line, in
   prose.
9. **Blind check.** Retranslate the doubtful sentences without sight of the
   draft; record differences.
10. **Completeness.** Check the day's commemorations against the edition's own
    index and against the 1868 printing's list for the day.
11. **Build and check** the page with the tools; commit.

## Fallback

PROPOSED: give up on 1819 and use Athens 1868 as the base text if either holds
after Phase 0 and the pilot transcription: no complete scan of all three volumes
can be found, or the checked transcription still has more than 5 wrong words in
100 after correction against the image. Report the figures and wait for a
decision; do not switch on your own.

## Pilot report

Write `pilot-report.md` with:

- scan used, and what was found and not found in Phase 0;
- layout and typeface findings;
- wrong words per 100, before and after correction;
- number of commemorations, sentences, and words in the day; time and cost
  taken; an estimate for the whole work from those figures;
- share of words the New Testament known-words list covered;
- every PROPOSED rule, with what happened when it was followed;
- each Unknown above: answered, or still open;
- problems with the conventions that the day exposed.

## After the pilot

Decided only after the report is read: the base text, the known-words rule, the
identifiers, and the order of the remaining months.

## Out of scope for now

- The front matter of volume 1.
- An idiomatic reading version.
- Print design.
