#!/usr/bin/env python3
"""Check every day file, and every supplement to a month, against CONVENTIONS.md. Exit status 1 on any failure.

Adapted from tools/check_chapters.py of Writings-of-the-Greek-Fathers. It checks the markup, the
identifiers, the reference to the Venice printing, that a footnote names the sentence that calls it, the
statuses, confidences, note types and parses, that a word lacks a parse and gloss only if it is a known
word, that every capitalised lemma is in names.tsv or
glossary.tsv, and that the stage in status.tsv is not ahead of the lowest status of the day's sentences.

Also warn of each Greek word that breaks a rule of accentuation or breathing (tools/accentuation.py), or,
where the downloads in references/ exist, whose form is neither parsed nor attested
(tools/morphology.py), unless a textual note of its sentence names it or its lemma is in names.tsv.
Warnings do not change the exit status.

Run from the repository root:  python3 tools/check_days.py
"""
import glob
import html
import re
import sys
import unicodedata
from html.parser import HTMLParser

import accentuation
import morphology
from build_day import KNOWN_WORDS, normalise_form

STATUSES = {"transcribed", "segmented", "annotated", "drafted", "checked", "revised", "final"}
CONFIDENCES = {"secure", "probable", "doubtful"}
NOTE_TYPES = {"grammar", "lexical", "source", "scripture", "textual", "historical"}
TENSES = {"present", "imperfect", "future", "aorist", "perfect", "pluperfect", "future-perfect"}
VOICES = {"active", "middle", "passive", "middle-passive"}
MOODS = {"indicative", "subjunctive", "optative", "imperative"}
PERSONS = {"first-person", "second-person", "third-person"}
CASES = {"nominative", "genitive", "dative", "accusative", "vocative"}
GENDERS = {"masculine", "feminine", "neuter"}
NUMBERS = {"singular", "dual", "plural"}
STANDALONE_TAGS = {"preposition", "conjunction", "adverb", "particle", "interjection", "numeral"}
DECLINED = {"noun", "adjective", "pronoun", "article"}
VOID_ELEMENTS = {"meta", "link", "input", "br", "img"}
PARTS = {"heading", "verses", "notice", "footnote", "prayer", "hymn"}
STATUS_ORDER = ["transcribed", "segmented", "annotated", "drafted", "checked", "revised", "final"]
# Forms of the vernacular that the vocabulary of the other repository has no tag for.
INDECLINABLE = {"participle-present-active-indeclinable", "pronoun-indeclinable", "adjective-indeclinable"}


def first_column(path):
    with open(path, encoding="utf-8") as table:
        return {line.split("\t")[0] for line in list(table)[1:]}


NAMES = first_column("names.tsv")
GLOSSARY_TERMS = first_column("glossary.tsv")


def alternatives(values):
    return "(?:" + "|".join(sorted(values, key=len, reverse=True)) + ")"


PARSE_PATTERN = re.compile(
    "(?:"
    + alternatives(STANDALONE_TAGS)
    + "|" + alternatives(INDECLINABLE)
    + f"|verb-{alternatives(TENSES)}-{alternatives(VOICES)}-{alternatives(MOODS)}-{alternatives(PERSONS)}-{alternatives(NUMBERS)}"
    + f"|participle-{alternatives(TENSES)}-{alternatives(VOICES)}-{alternatives(CASES)}-{alternatives(GENDERS)}-{alternatives(NUMBERS)}"
    + f"|infinitive-{alternatives(TENSES)}-{alternatives(VOICES)}"
    + f"|{alternatives(DECLINED)}-{alternatives(CASES)}-{alternatives(GENDERS)}-{alternatives(NUMBERS)}"
    + r")\??"
)


class BalanceChecker(HTMLParser):
    def __init__(self):
        super().__init__()
        self.open_elements = []
        self.problems = []

    def handle_starttag(self, tag, attributes):
        if tag not in VOID_ELEMENTS:
            self.open_elements.append(tag)

    def handle_endtag(self, tag):
        if not self.open_elements or self.open_elements.pop() != tag:
            self.problems.append(f"unbalanced closing tag </{tag}>")


def table_stages():
    """The stage recorded in status.tsv for each day identifier."""
    with open("status.tsv", encoding="utf-8") as table:
        rows = [line.rstrip("\n").split("\t") for line in table]
    stage = rows[0].index("stage")
    return {row[0]: row[stage] for row in rows[1:]}


STAGES = table_stages()


def attribute(name, attributes):
    match = re.search(rf'\b{name}="([^"]*)"', attributes)
    return html.unescape(match.group(1)) if match else None


def check_words(identifier, body, textual_notes):
    problems, warnings = [], []
    words = re.findall(r'<span class="word(?: known)?"([^>]*)>([^<]*)</span>', body)
    known = re.findall(r'<span class="word known"([^>]*)>([^<]*)</span>', body)
    if not words:
        problems.append(f"{identifier}: no annotated word")
    for attributes, form in words:
        if (attributes, form) in known:
            if (normalise_form(html.unescape(form)), attribute("data-lemma", attributes)) not in KNOWN_WORDS:
                problems.append(f"{identifier}: {form} is marked as known, but is not in the tables of known words")
            if "data-parse" in attributes or "data-gloss" in attributes:
                problems.append(f"{identifier}: known word {form} carries a parse or gloss")
            continue
        lemma, parse = attribute("data-lemma", attributes), attribute("data-parse", attributes)
        if not lemma or not parse or not attribute("data-gloss", attributes):
            problems.append(f"{identifier}: {form} lacks lemma, parse or gloss")
            continue
        if not PARSE_PATTERN.fullmatch(parse):
            problems.append(f"{identifier}: {form} has a parse outside the vocabulary: {parse}")
        if 'tabindex="0"' not in attributes:
            problems.append(f"{identifier}: {form} lacks tabindex")
        if lemma[:1].isupper() and lemma not in NAMES | GLOSSARY_TERMS:
            problems.append(f"{identifier}: capitalised lemma {lemma} is in neither names.tsv nor glossary.tsv")
    names = {html.unescape(form) for attributes, form in words if attribute("data-lemma", attributes) in NAMES}
    for greek in re.findall(r'<(p|span) lang="grc">(.*?)</\1>(?=</p>|\n)', body, re.S):
        bare_text = re.sub(r"<[^>]+>", "", greek[1].replace("<br>", "\n"))
        text = unicodedata.normalize("NFC", html.unescape(bare_text))
        if re.sub(r'<span class="word(?: known)?"[^>]*>[^<]*</span>|<br>|[\s()\d.,;:!·„“✠*]|\[|\]', "", greek[1]):
            problems.append(f"{identifier}: Greek outside an annotated word")
        broken = set()
        for _, word, problem in accentuation.problems(text, page=False):
            if word not in textual_notes:
                warnings.append(f"{identifier}: {word}: {problem}")
                broken.add(word)
        for word in morphology.GREEK_WORD.findall(text):
            bare = word.rstrip(accentuation.APOSTROPHES)
            if (bare not in broken | names and bare not in textual_notes and not word.isupper()
                    and morphology.unknown(word)):
                warnings.append(f"{identifier}: {word}: neither parsed nor attested")
    return problems, warnings


def check_day(day_path):
    """The day's problems, which fail the check, and its warnings."""
    problems, warnings = [], []
    with open(day_path, encoding="utf-8") as day:
        day_text = day.read()
    if unicodedata.normalize("NFC", day_text) != day_text:
        problems.append("text is not in Unicode normalization form C")
    balance_checker = BalanceChecker()
    balance_checker.feed(day_text)
    problems += balance_checker.problems
    if balance_checker.open_elements:
        problems.append(f"unclosed elements: {balance_checker.open_elements}")

    author, work, month, day = re.search(r"([^/]+)/([^/]+)/([a-z]+)/(day-\d\d|supplement)\.html$", day_path).groups()
    day_identifier = f"{author.split('-')[0]}-{work}-{month}-{day}"
    units = re.findall(r'<article id="([^"]*)">(.*?)</article>', day_text, re.S)
    commemorations = [identifier for identifier, _ in units if "-commemoration-" in identifier]
    expected = [f"{day_identifier}-commemoration-{number:02d}" for number in range(1, len(commemorations) + 1)]
    found_units = [identifier for identifier, _ in units]
    if day == "supplement":
        if not units or found_units != [f"{day_identifier}-text-{number:02d}" for number in range(1, len(units) + 1)]:
            problems.append("the units are not the texts in order")
    else:
        if found_units[:1] == [f"{day_identifier}-opening"]:
            found_units = found_units[1:]
        if not expected or found_units != [*expected, f"{day_identifier}-closing"]:
            problems.append("the units are not the opening if there is one, the commemorations in order, and the closing")

    statuses = []
    for unit_identifier, unit_text in units:
        previous = ""
        for number, (attributes, body) in enumerate(
                re.findall(r"<section\b([^>]*)>(.*?)</section>", unit_text, re.S), 1):
            identifier = attribute("id", attributes) or "(no identifier)"
            if identifier != f"{unit_identifier}-sentence-{number:03d}":
                problems.append(f"{identifier}: identifier does not match its place")
            part, called_by = attribute("data-part", attributes), attribute("data-footnote-of", attributes)
            if part not in PARTS:
                problems.append(f"{identifier}: missing or unknown data-part")
            if (part == "footnote") != (called_by is not None):
                problems.append(f"{identifier}: a footnote, and nothing else, names the sentence that calls it")
            if called_by and called_by != previous:
                problems.append(f"{identifier}: the footnote does not stand after the sentence that calls it")
            if not called_by:
                previous = identifier
            column = "-(?:left|right)" if part == "footnote" else ""
            if not re.fullmatch(rf"[123]:\d{{1,3}}{column}", attribute("data-venice-1819", attributes) or ""):
                problems.append(f"{identifier}: missing or malformed data-venice-1819")
            if len(re.findall(r'<p lang="grc">', body)) != 1:
                problems.append(f"{identifier}: expected exactly one Greek paragraph")
            english = re.findall(r'<p lang="en"([^>]*)>(.*?)</p>', body, re.S)
            if len(english) != 1:
                problems.append(f"{identifier}: expected exactly one English paragraph")
                continue
            status = attribute("data-status", english[0][0])
            if status not in STATUSES:
                problems.append(f"{identifier}: missing or unknown data-status")
            else:
                statuses.append(status)
            if attribute("data-confidence", english[0][0]) not in CONFIDENCES:
                problems.append(f"{identifier}: missing or unknown data-confidence")
            greek = re.search(r'<p lang="grc">(.*?)</p>', body, re.S).group(1)
            if part == "verses" and greek.count("<br>") != english[0][1].count("<br>"):
                problems.append(f"{identifier}: the verses are not translated line for line")
            notes = re.findall(r'<aside class="note" data-type="([^"]*)">(.*?)</aside>', body, re.S)
            problems += [f"{identifier}: unknown note type {kind}" for kind, _ in notes if kind not in NOTE_TYPES]
            found = check_words(identifier, body, " ".join(text for kind, text in notes if kind == "textual"))
            problems += found[0]
            warnings += found[1]
    if not statuses:
        problems.append("no sentences found")
        return problems, warnings
    recorded, lowest = STAGES.get(day_identifier), min(statuses, key=STATUS_ORDER.index)
    if recorded not in STATUS_ORDER:
        problems.append(f"status.tsv has no stage for {day_identifier}")
    elif STATUS_ORDER.index(recorded) > STATUS_ORDER.index(lowest):
        problems.append(f"status.tsv gives the stage {recorded}, but a sentence is only {lowest}")
    return problems, warnings


def main():
    day_paths = sorted(glob.glob("*/*/*/day-[0-9][0-9].html") + glob.glob("*/*/*/supplement.html"))
    failure_count = warning_count = 0
    for day_path in day_paths:
        problems, warnings = check_day(day_path)
        for problem in problems:
            print(f"{day_path}: {problem}")
        for warning in warnings:
            print(f"{day_path}: warning: {warning}")
        failure_count += len(problems)
        warning_count += len(warnings)
    unchecked = "" if morphology.available() else "; word forms not checked, as references/ lacks the downloads"
    print(f"{len(day_paths)} files checked, {failure_count} problems, {warning_count} warnings{unchecked}")
    sys.exit(1 if failure_count else 0)


if __name__ == "__main__":
    main()
