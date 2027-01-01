#!/usr/bin/env python3
"""Build the HTML file of one day, or of the supplement to a month, from its machine-draft JSON file.

Run from the repository root:
    python3 tools/build_day.py machine-drafts/NAME.json [--force]

The HTML is the canonical text once it exists. This tool creates it, or recreates it while it is still
wholly a machine draft. It refuses to overwrite a day in which any sentence has the status "checked",
"revised" or "final", unless --force is given, because that would discard a person's work.

Adapted from tools/build_chapter.py of Writings-of-the-Greek-Fathers. The draft holds units (the opening,
the commemorations, the closing), each with its sentences. The draft of a supplement has "supplement": true in
place of "day", and its units are the texts printed after the month.

Token syntax inside the "greek" and "margin" fields:
    form{lemma|parse|gloss}   an annotated word; a known word is built with its lemma only
    /                         the end of a line of verse
    anything else             printed marks and note numbers, kept as they stand
Syntax inside the "english" field:
    /                         the end of a line of verse
    {{reference|words}}       wording taken from the project's English Bible
    [[words]]                 words supplied for the English
"""
import hashlib
import html
import json
import os
import re
import sys
import unicodedata

ANNOTATED_WORD = re.compile(r"([^\s{}(\[„]+)\{([^|}]*)\|([^|}]*)\|([^}]*)\}")
SCRIPTURE = re.compile(r"\{\{([^|}]*)\|([^}]*)\}\}")
SUPPLIED = re.compile(r"\[\[([^\]]*)\]\]")
STATUSES_READ_BY_A_PERSON = ("checked", "revised", "final")


def normalise_form(form):
    """Lower case, with a grave accent turned to acute, so one table row serves both."""
    decomposed = unicodedata.normalize("NFD", form.lower()).replace("\u0300", "\u0301")
    return unicodedata.normalize("NFC", decomposed)


def read_known_words():
    """The pairs of form and lemma that carry no parse or gloss."""
    pairs = set()
    for path in ("known-word-forms.tsv", "known-vernacular-word-forms.tsv"):
        with open(path, encoding="utf-8") as table:
            pairs |= {tuple(line.rstrip("\n").split("\t")[:2]) for line in list(table)[1:]}
    return pairs


KNOWN_WORDS = read_known_words()


def build_greek(source):
    def span(match):
        form, lemma, parse, gloss = (html.escape(part) for part in match.groups())
        if (normalise_form(match.group(1)), match.group(2)) in KNOWN_WORDS:
            return f'<span class="word known" data-lemma="{lemma}">{form}</span>'
        return (f'<span class="word" tabindex="0" data-lemma="{lemma}" data-parse="{parse}" '
                f'data-gloss="{gloss}">{form}</span>')
    built = ANNOTATED_WORD.sub(span, source)
    if "{" in built or "}" in built:
        raise SystemExit(f"a word is not annotated as form{{lemma|parse|gloss}}: {source}")
    return built.replace(" / ", "<br>")


def build_english(source):
    built = html.escape(source, quote=False)
    built = SCRIPTURE.sub(r'<q class="scripture" data-reference="\1">\2</q>', built)
    built = SUPPLIED.sub(r'<span class="supplied">\1</span>', built)
    return built.replace(" / ", "<br>")


def build_sentence(sentence, unit_identifier):
    identifier = f'{unit_identifier}-sentence-{sentence["number"]}'
    footnote_of = f' data-footnote-of="{unit_identifier}-sentence-{sentence["footnote_of"]}"' if "footnote_of" in sentence else ""
    lines = [f'<section class="sentence" id="{identifier}" data-part="{sentence["part"]}"{footnote_of} '
             f'data-venice-1819="{sentence["venice_1819"]}">']
    if "margin" in sentence:
        lines.append(f'  <p class="margin"><span lang="grc">{build_greek(sentence["margin"])}</span></p>')
    lines += [
        f'  <p lang="grc">{build_greek(sentence["greek"])}</p>',
        f'  <p lang="en" data-status="{sentence["status"]}" data-confidence="{sentence["confidence"]}">'
        f'{build_english(sentence["english"])}</p>',
        '  <details class="reasoning"><summary>Reasoning</summary>'
        f'<p>{html.escape(sentence["reasoning"], quote=False)}</p></details>',
    ]
    if sentence["notes"]:
        lines.append(f'  <details class="notes"><summary>Notes ({len(sentence["notes"])})</summary>')
        lines += [f'    <aside class="note" data-type="{note_type}">{html.escape(text, quote=False)}</aside>'
                  for note_type, text in sentence["notes"]]
        lines.append("  </details>")
    return lines + ["</section>"]


def build_day(draft):
    with open("style.css", "rb") as stylesheet:
        version = hashlib.sha256(stylesheet.read()).hexdigest()[:12]
    lines = [
        "<!DOCTYPE html>",
        '<html lang="en">',
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f'<title>{html.escape(draft["title"])}</title>',
        f'<link rel="stylesheet" href="../../../style.css?version={version}">',
        "</head>",
        "<body>",
        "<header>",
        f'<h1>{html.escape(draft["title"])}</h1>',
        f'<p class="metadata">{html.escape(draft["description"], quote=False)}</p>',
        '<p class="controls"><label><input type="checkbox" id="hide-english"> '
        "Hide the English, to attempt each sentence first</label></p>",
        "</header>",
        "<main>",
    ]
    for unit in draft["units"]:
        unit_identifier = f'{day_identifier(draft)}-{unit["identifier"]}'
        lines += [f'<article id="{unit_identifier}">', f'<h2>{html.escape(unit["title"])}</h2>']
        for sentence in unit["sentences"]:
            lines += build_sentence(sentence, unit_identifier)
        lines.append("</article>")
    return "\n".join(lines + ["</main>", "</body>", "</html>", ""])


def file_name(draft):
    return "supplement" if draft.get("supplement") else f'day-{draft["day"]:02d}'


def day_identifier(draft):
    return f'{draft["identifier_prefix"]}-{draft["month"]}-{file_name(draft)}'


def main():
    arguments = [argument for argument in sys.argv[1:] if argument != "--force"]
    force = "--force" in sys.argv[1:]
    if len(arguments) != 1:
        raise SystemExit(__doc__)
    with open(arguments[0], encoding="utf-8") as source:
        draft = json.load(source)
    day_path = f'{draft["directory"]}/{draft["month"]}/{file_name(draft)}.html'
    if os.path.exists(day_path) and not force:
        with open(day_path, encoding="utf-8") as day:
            existing = day.read()
        if any(f'data-status="{status}"' in existing for status in STATUSES_READ_BY_A_PERSON):
            raise SystemExit(f"{day_path} holds sentences revised by a person; not overwriting without --force")
    # Build before opening the file for writing, so that a draft that fails to build leaves the day as it was.
    page = build_day(draft)
    os.makedirs(os.path.dirname(day_path), exist_ok=True)
    with open(day_path, "w", encoding="utf-8") as day:
        day.write(page)
    print(f"{day_path} written, {sum(len(unit['sentences']) for unit in draft['units'])} sentences")


if __name__ == "__main__":
    main()
