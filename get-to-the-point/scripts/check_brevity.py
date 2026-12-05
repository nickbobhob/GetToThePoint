#!/usr/bin/env python3
"""Mechanical Get to the Point checker. Standard library only.

Reads the draft the way get-to-the-point/references/rules.md ("What the checker
reads") says, and tests the rules marked "mechanical (checker)". Every
threshold comes from the checker-thresholds block in rules.md.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from dataclasses import asdict, dataclass
from decimal import Decimal
from pathlib import Path

DEFAULT_RULES = Path(__file__).resolve().parent.parent / "references" / "rules.md"
DASHES = ("\u2013", "\u2014")
SOURCE_MARKER = "=== SOURCE ==="
ITEM_LABEL = re.compile(r"^\d+\s+(?:big|fun)\s+thing\s*:\s*", re.I)
BOLD_LABEL = re.compile(r"^\*\*\s*([^*:]{1,60}?)\s*(?::\s*\*\*|\*\*\s*:)\s*")
CAPS_LABEL = re.compile(r"^([A-Z][A-Z0-9'&/ ]{1,59}?)\s*:\s*")
LIST_ITEM = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")
HEADING = re.compile(r"^(#{1,6})\s+(.*)$")
SALUTATION = re.compile(r"^[^\s,]+(?:\s+[^\s,]+){0,3},$")
COUNTED = r"\s+(?:reasons|points|things|steps|items|takeaways|slides|ideas|questions|changes)\b"
COUNT_LINE = re.compile(r"\d[\d,]*\s+words?\b.*\bmin", re.I)
ABBREVIATIONS = {"e.g.", "i.e.", "mr.", "mrs.", "ms.", "dr.", "vs.", "etc.", "st.", "inc.",
                 "jan.", "feb.", "mar.", "apr.", "aug.", "sept.", "sep.", "oct.", "nov.", "dec.",
                 "corp.", "co.", "ltd.", "approx.", "est.", "jr.", "sr."}
NUMBER_ABBREVIATIONS = {"no."}  # an abbreviation only before a digit: "No. 1"
NUMBER_WORDS = {w: i for i, w in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve thirteen "
    "fourteen fifteen sixteen seventeen eighteen nineteen twenty".split())}
MULTIPLIERS = {"hundred": 10**2, "thousand": 10**3, "million": 10**6, "billion": 10**9,
               "k": 10**3, "m": 10**6, "b": 10**9}
NUMBER = re.compile(
    r"(?<![\w.])(?:(?P<t>[A-Za-z]{1,3}\d+)\b|(?P<d>\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?)"
    r"(?:\s?(?P<w>hundred|thousand|million|billion)\b|(?P<s>[kmb])\b)?"
    r"|(?P<n>" + "|".join(sorted(NUMBER_WORDS, key=len, reverse=True)) + r")\b"
    r"(?:\s+(?P<w2>hundred|thousand|million|billion)\b)?)", re.I)


@dataclass
class Finding:
    rule_id: str
    severity: str
    message: str
    line: int | None = None


def load_thresholds(rules_path: Path) -> dict:
    text = Path(rules_path).read_text(encoding="utf-8")
    m = re.search(r"<!-- checker-thresholds -->\s*```json\s*(.*?)```", text, re.S)
    if not m:
        raise ValueError("no checker-thresholds block in " + str(rules_path))
    return json.loads(m.group(1))


# ---------- text helpers ----------

def norm(s: str) -> str:
    return s.replace("\u2019", "'").replace("\u2018", "'")


def fold(s: str) -> str:
    s = unicodedata.normalize("NFKD", norm(s))
    return "".join(c for c in s if not unicodedata.combining(c)).casefold()


def clean(s: str) -> str:
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    return s.replace("**", "").replace("__", "")


def count_words(s: str) -> int:
    return sum(1 for t in s.split() if re.search(r"\w", t))


def split_sentences(text: str) -> list[str]:
    out: list[str] = []
    for part in re.split(r"(?<=[.!?])[\"')\]]*\s+", text.strip()):
        if not part.strip():
            continue
        last = out[-1].split()[-1] if out else ""
        if out and (last.lower() in ABBREVIATIONS
                    or (last.lower() in NUMBER_ABBREVIATIONS and part[:1].isdigit())
                    or re.fullmatch(r"(?:[A-Za-z]\.)+", last)):
            out[-1] += " " + part
        else:
            out.append(part)
    return [s for s in out if re.search(r"\w", s)]


def split_label(text: str, th: dict, plain: bool):
    """Return (label or None, rest, well_formed) for a line that starts with an label."""
    t = norm(text.strip())
    m = BOLD_LABEL.match(t)
    if m:
        return m.group(1).strip(), t[m.end():], True
    m = CAPS_LABEL.match(t)
    if m and plain and any(c.isalpha() for c in m.group(1)):
        return m.group(1).strip(), t[m.end():], True
    for lab in th["standard_labels"]:
        m = re.match(r"(" + re.escape(norm(lab)) + r")\s*:\s*", t, re.I)
        if m:
            return m.group(1), t[m.end():], False
    return None, t, False


def headline_words(text: str, th: dict, plain: bool) -> int:
    t = re.sub(r"^#+\s*", "", norm(text.strip()))
    t = re.sub(r"^subject\s*:\s*", "", t, flags=re.I)
    for _ in range(2):
        t = ITEM_LABEL.sub("", t)
        label, rest, _ok = split_label(t, th, plain)
        if label:
            t = rest
    return count_words(clean(t))


# ---------- draft model ----------

def build_blocks(lines, th=None, plain=False):
    """Group (lineno, text) pairs into blocks: dicts with kind h/p/list and lines.

    With thresholds given, a line that starts with an label always starts a new
    paragraph block, even with no blank line before it."""
    blocks: list[dict] = []
    cur = None
    for no, t in lines:
        if not t.strip():
            cur = None
        elif HEADING.match(t):
            blocks.append({"kind": "h", "lines": [(no, t.strip())]})
            cur = None
        elif LIST_ITEM.match(t):
            if cur is None or cur["kind"] != "list":
                cur = {"kind": "list", "lines": []}
                blocks.append(cur)
            cur["lines"].append((no, LIST_ITEM.sub("", t, 1).strip()))
        elif cur is not None and cur["kind"] == "list" and t[0].isspace():
            no0, prev = cur["lines"][-1]
            cur["lines"][-1] = (no0, prev + " " + t.strip())
        else:
            if cur is None or cur["kind"] != "p" or (th is not None and split_label(t, th, plain)[0]):
                cur = {"kind": "p", "lines": []}
                blocks.append(cur)
            cur["lines"].append((no, t.strip()))
    return blocks


def pop_first_line(blocks):
    first = blocks[0]["lines"].pop(0)
    if not blocks[0]["lines"]:
        blocks.pop(0)
    return first


def strip_email_frame(nonempty):
    """Line numbers of the salutation and the sign-off (with an optional name line)."""
    drop: set[int] = set()
    if len(nonempty) > 2 and SALUTATION.match(nonempty[1][1].strip()):
        drop.add(nonempty[1][0])
    tail = [x for x in nonempty[2:] if x[0] not in drop]
    if tail and SALUTATION.match(tail[-1][1].strip()):
        drop.add(tail[-1][0])
    elif len(tail) > 1 and SALUTATION.match(tail[-2][1].strip()) and count_words(tail[-1][1]) <= 4:
        drop.update((tail[-2][0], tail[-1][0]))
    return drop


def is_item_heading(block) -> bool:
    m = HEADING.match(block["lines"][0][1]) if block["kind"] == "h" else None
    return bool(m) and len(m.group(1)) in (2, 3)


def parse(draft: str, fmt: str, th: dict, plain: bool):
    """Return (blocks, headlines, pieces, count_line_no). A piece is a list of blocks."""
    lines = [(i + 1, t) for i, t in enumerate(draft.split("\n"))]
    if fmt == "email":
        drop = strip_email_frame([x for x in lines if x[1].strip()])
        lines = [x for x in lines if x[0] not in drop]
    blocks = build_blocks(lines, th, plain)
    headlines: list[tuple[int, str]] = []
    pieces: list[list[dict]] = []
    count_no = None
    if not blocks or fmt == "social":
        return blocks, headlines, pieces, count_no
    first = pop_first_line(blocks)
    if fmt in ("update", "email", "meeting"):
        headlines.append(first)
        pieces.append(blocks)
    elif fmt == "newsletter":
        if blocks and blocks[0]["kind"] == "p" and COUNT_LINE.search(blocks[0]["lines"][0][1]):
            count_no = pop_first_line(blocks)[0]
        item = None
        for b in blocks:
            if is_item_heading(b):
                headlines.append(b["lines"][0])
                item = []
                pieces.append(item)
            elif item is not None:
                item.append(b)
    else:  # speech, presentation: the title and each ## or ### heading
        headlines.append(first)
        headlines.extend(b["lines"][0] for b in blocks if is_item_heading(b))
    return blocks, headlines, pieces, count_no


# ---------- rules ----------

def para_text(block, th, plain):
    return " ".join(split_label(t, th, plain)[1] for _no, t in block["lines"])


def check_headlines(headlines, th, plain, out):
    for no, text in headlines:
        n = headline_words(text, th, plain)
        if n > th["headline_max_words"]:
            out.append(Finding("GTP-STRUCT-HEADLINE", "error",
                               f"Headline has {n} words; the limit is {th['headline_max_words']}.", no))


def check_piece(blocks, th, plain, short, out, head_no=None):
    if blocks and blocks[0]["kind"] == "p" and not split_label(blocks[0]["lines"][0][1], th, plain)[0]:
        n = len(split_sentences(clean(para_text(blocks[0], th, plain))))
        if n > th["lede_max_sentences"]:
            out.append(Finding("GTP-STRUCT-LEDE", "error",
                               f"Lede has {n} sentences; it must be {th['lede_max_sentences']}.",
                               blocks[0]["lines"][0][0]))
    if short:
        return
    labelled = [(no, split_label(t, th, plain)[0], b) for b in blocks if b["kind"] != "h"
                for no, t in b["lines"]]
    if not any(lab for _no, lab, _b in labelled):
        out.append(Finding("GTP-STRUCT-WHY", "warn", 'No label found; add a bold "Why it matters:".',
                           head_no))
    for no, lab, b in labelled:
        if lab and fold(lab) == "why it matters" and b["kind"] == "p":
            n = len(split_sentences(clean(para_text(b, th, plain))))
            if n >= 3:
                out.append(Finding("GTP-STRUCT-WHY", "warn",
                                   f'"Why it matters" has {n} sentences; aim for one, two at most.', no))


def check_labels_bold(blocks, th, plain, out):
    for b in blocks:
        if b["kind"] == "h":
            continue
        for no, t in b["lines"]:
            label, _rest, ok = split_label(t, th, plain)
            if label and not ok:
                out.append(Finding("GTP-STYLE-LABEL-BOLD", "warn",
                                   f'Label "{label}" should be bold with a colon'
                                   + (" or ALL CAPS in plain mode." if plain else "."), no))


def check_lengths(blocks, th, plain, out):
    for b in blocks:
        if b["kind"] == "h":
            continue
        if b["kind"] == "list":
            units = [(no, split_label(t, th, plain)[1]) for no, t in b["lines"]]
        else:
            units = [(b["lines"][0][0], para_text(b, th, plain))]
        for no, text in units:
            sents = split_sentences(clean(text))
            for s in sents:
                n = count_words(s)
                if n > th["sentence_max_words"]:
                    out.append(Finding("GTP-WORDS-SENTENCE-LEN", "warn",
                                       f"Sentence has {n} words; the limit is {th['sentence_max_words']}.", no))
            if b["kind"] == "p" and len(sents) > th["paragraph_max_sentences"]:
                out.append(Finding("GTP-STYLE-PARAGRAPH-LEN", "warn",
                                   f"Paragraph has {len(sents)} sentences; the limit is "
                                   f"{th['paragraph_max_sentences']}.", no))


def weak_pattern(entry: str):
    words = fold(entry).split()
    last = re.escape(words[-1])
    forms = [last, last + "s", last + "es", last + "ed", last + "ing"]
    if words[-1].endswith("e"):
        forms += [last[:-1] + "ing", last + "d"]
    if re.search(r"[^aeiou]y$", words[-1]):
        forms += [last[:-1] + "ies", last[:-1] + "ied"]
    body = r"\s+".join([re.escape(w) for w in words[:-1]] + ["(?:" + "|".join(forms) + ")"])
    return re.compile(r"(?<![\w'])" + body + r"(?!\w)")


def check_weak(lines, th, out):
    pats = [(e, weak_pattern(e)) for e in th["weak_words"]]
    for no, t in lines:
        f = fold(t)
        for entry, p in pats:
            for m in p.finditer(f):
                out.append(Finding("GTP-WORDS-WEAK", "warn",
                                   f'Weak word "{m.group(0)}" (from "{entry}"); use a plainer word.', no))


def number_value(m) -> str:
    if m.group("t"):  # letter-prefixed date token such as Q3, FY26, H2: compared whole
        return m.group("t").upper()
    if m.group("d"):
        v = Decimal(m.group("d").replace(",", ""))
        mult = m.group("w") or m.group("s")
    else:
        v = Decimal(NUMBER_WORDS[m.group("n").lower()])
        mult = m.group("w2")
    if mult:
        v *= MULTIPLIERS[mult.lower()]
    return format(v.normalize(), "f")


def is_pronoun_one(text, m) -> bool:
    """The word "one" as a pronoun ("no one", "one of them") is not a number."""
    if (m.group("n") or "").lower() != "one":
        return False
    prev = re.search(r"([\w']+)\W*$", text[:m.start()])
    nxt = re.match(r"\W*(\w+|')", text[m.end():])
    return bool((prev and prev.group(1).lower() in
                 {"no", "any", "every", "which", "each", "the", "this", "that", "another"})
                or (nxt and nxt.group(1).lower() in {"of", "another", "'", "s"}))


def source_numbers(text: str) -> set[str]:
    return {number_value(m) for m in NUMBER.finditer(text) if not is_pronoun_one(text, m)}


def check_numbers(lines, blocks, count_no, source, allow, out):
    known = source_numbers(source)
    allowed = {number_value(m) for a in allow for m in NUMBER.finditer(str(a))}
    own_counts = {str(len(b["lines"])) for b in blocks if b["kind"] == "list"}
    own_counts.add(str(sum(1 for b in blocks if is_item_heading(b))))
    for no, t in lines:
        if no == count_no:  # (b) the count line
            continue
        marker = re.match(r"^\s*(\d+)[.)]\s", t)  # (a) list marker
        labels = [m.span() for m in re.finditer(r"\b1\s+(?:big|fun)\s+thing\b", t, re.I)]  # (c)
        for m in NUMBER.finditer(t):
            if is_pronoun_one(t, m) or (marker and m.start() == marker.start(1)) \
                    or any(a <= m.start() < b for a, b in labels):
                continue
            v = number_value(m)
            if v in known or v in allowed:  # (d) --allow
                continue
            if v in own_counts and re.match(COUNTED, t[m.end():], re.I):  # (e) own item count
                continue
            out.append(Finding("GTP-HOUSE-FIDELITY-NUMBERS", "error",
                               f'Number "{m.group(0)}" (value {v}) is not in the source.', no))


def fenced_lines(lines) -> set[int]:
    """Line numbers inside fenced code blocks, fences included."""
    inside, out = False, set()
    for no, t in lines:
        if t.lstrip().startswith("```"):
            out.add(no)
            inside = not inside
        elif inside:
            out.add(no)
    return out


def check_plain_marks(lines, fenced, out):
    """Plain mode: the destination cannot show bold, so no ** and no # heading marks."""
    for no, t in lines:
        if no in fenced:
            continue
        if "**" in t:
            out.append(Finding("GTP-STYLE-LABEL-BOLD", "warn",
                               "Bold (**) in plain mode; write labels in ALL CAPS with a colon.", no))
        if HEADING.match(t.strip()):
            out.append(Finding("GTP-STYLE-LABEL-BOLD", "warn",
                               "Heading mark (#) in plain mode; the destination shows it as text.", no))


def reading_time(words: int, wpm: int) -> str:
    half = max(1, int(words / wpm * 2 + 0.5))
    whole, odd = divmod(half, 2)
    return f"{whole or ''}{chr(0xBD) if odd else ''} min"


# ---------- entry points ----------

def check(draft: str, thresholds: dict, *, fmt: str = "update", plain: bool = False,
          source: str | None = None, allow_numbers: tuple[str, ...] = ()) -> list[Finding]:
    th = thresholds
    if fmt not in th["v1_formats"]:
        raise ValueError(f"unknown format {fmt!r}; choose one of {', '.join(th['v1_formats'])}")
    out: list[Finding] = []
    raw_lines = [(i + 1, t) for i, t in enumerate(draft.split("\n"))]
    total = count_words(draft)
    short = total <= th["short_note_max_words"]
    blocks, headlines, pieces, count_no = parse(draft, fmt, th, plain)

    fenced = fenced_lines(raw_lines)
    for no, t in raw_lines:
        if any(d in t for d in DASHES):
            out.append(Finding("GTP-HOUSE-NO-DASH", "error",
                               "Em dash or en dash found; use a comma, period, colon or parentheses. "
                               'In an exact quote write "-" for an en dash and "--" for an em dash.', no))
    if plain:
        check_plain_marks(raw_lines, fenced, out)
    check_headlines(headlines, th, plain, out)
    for (head_no, _head), piece in zip(headlines, pieces):
        check_piece(piece, th, plain, short, out, head_no)
    if not short:
        check_labels_bold(blocks, th, plain, out)
    check_lengths(blocks, th, plain, out)
    check_weak(raw_lines, th, out)
    if source is not None:
        check_numbers(raw_lines, build_blocks(raw_lines, th, plain), count_no, source, allow_numbers, out)
    out.append(Finding("GTP-INFO-COUNT", "info",
                       f"{total} words, {reading_time(total, th['reading_wpm'])} reading time."))
    out.sort(key=lambda f: (f.line is None, f.line or 0))
    return out


def split_source_marker(text: str):
    """Split stdin at a line that is exactly SOURCE_MARKER: (draft, source or None)."""
    lines = text.split("\n")
    for i, line in enumerate(lines):
        if line.rstrip() == SOURCE_MARKER:
            return "\n".join(lines[:i]), "\n".join(lines[i + 1:])
    return text, None


def main(argv=None) -> int:
    th = load_thresholds(DEFAULT_RULES)
    ap = argparse.ArgumentParser(
        description="Check a draft against the mechanical Get to the Point rules.",
        epilog=f"When the draft comes from stdin, a line that is exactly '{SOURCE_MARKER}' ends the "
               "draft; the text after it is the source, as with --source (do not give both). "
               "Give --allow last.")
    ap.add_argument("draft", nargs="?",
                    help=f"draft file (default: stdin, optionally followed by '{SOURCE_MARKER}' and the source)")
    ap.add_argument("--format", default="update", choices=th["v1_formats"], dest="fmt")
    ap.add_argument("--plain", action="store_true", help="ALL-CAPS labels instead of bold")
    ap.add_argument("--source", help="source text file, enables the number fidelity check")
    ap.add_argument("--allow", nargs="+", action="extend", default=[], metavar="N",
                    help="extra numbers the user asked for; give --allow last, because it takes "
                         "every value after it, a draft file path included")
    ap.add_argument("--json", action="store_true", help="print findings as a JSON list")
    args = ap.parse_args(argv)
    try:
        draft = Path(args.draft).read_text(encoding="utf-8") if args.draft else sys.stdin.read()
        source = Path(args.source).read_text(encoding="utf-8") if args.source else None
    except OSError as e:
        ap.error(str(e))
    if not args.draft:
        draft, stdin_source = split_source_marker(draft)
        if stdin_source is not None:
            if source is not None:
                ap.error(f"give the source either after '{SOURCE_MARKER}' on stdin or with --source, not both")
            source = stdin_source
    if not draft.strip():
        ap.error("the draft is empty (if you used --allow, put it after the draft file path "
                 "and the other flags, because it takes every value after it)")
    findings = check(draft, th, fmt=args.fmt, plain=args.plain, source=source,
                     allow_numbers=tuple(args.allow))
    if args.json:
        print(json.dumps([asdict(f) for f in findings], ensure_ascii=False, indent=2))
    else:
        for f in findings:
            print(f"{f.severity} {f.rule_id} {f.line if f.line else '-'}: {f.message}")
    return 1 if any(f.severity == "error" for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main())
