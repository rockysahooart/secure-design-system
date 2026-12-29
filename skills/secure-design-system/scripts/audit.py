#!/usr/bin/env python3
"""Scan UI code for patterns that can put people at risk.

It reads text, not behavior, so treat every result as a question to look into.
Usage: python3 audit.py PATH [--also "word, two words"] [--json]
Use --also to add the risky actions in your industry, like "prescribe, evict".
Exit code: 0 when the scan ran, 2 when the path is wrong or holds no UI files.
"""
import argparse
import json
import re
import sys
from pathlib import Path

EXTENSIONS = {".jsx", ".tsx", ".js", ".ts", ".vue", ".svelte", ".html", ".astro"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", "coverage", "vendor"}
SKIP_FILE = re.compile(r"\.(test|spec|stories|min)\.[jt]sx?$|\.d\.ts$")
MAX_BYTES = 1_000_000

# (id, level, pattern, what could happen, what to try)
LINE_RULES = [
    ("vague-question", "next", re.compile(r"\bare you sure\b", re.I),
     "People click yes without knowing what will happen.",
     "Name the action and what it does, like 'Send $900 to Alex?'"),
    ("vague-button", "next", re.compile(r">\s*(ok|okay|confirm|yes|submit|proceed)\s*<", re.I),
     "The button doesn't say what it will do.",
     "Name it after the action, like 'Send $900'."),
    ("vague-error", "next", re.compile(r"(something went wrong|an error occurred|unknown error)", re.I),
     "People can't tell if the action happened or if they're safe.",
     "Say what didn't happen, what's still safe, and what to do next."),
    ("blocks-paste", "first", re.compile(r"onpaste\s*=.*(preventDefault|return false)|@paste\.prevent", re.I),
     "People can't use a password manager, so they pick weaker passwords.",
     "Allow pasting."),
    ("raw-html", "first", re.compile(r"dangerouslySetInnerHTML|v-html\s*=|\{@html\b|\.innerHTML\s*="),
     "Text from outside could run as code if it isn't cleaned first.",
     "Show it as plain text, or confirm that it's cleaned."),
    ("browser-confirm", "next", re.compile(r"\b(window\.)?confirm\s*\(\s*['\"`]"),
     "The browser's box can't show proof or a safer choice.",
     "Use a decision card for actions that can't be undone."),
    ("swallowed-error", "first", re.compile(r"catch\s*(\([^)]*\))?\s*\{\s*\}|\.catch\(\s*\(\s*\w*\s*\)\s*=>\s*(\{\s*\}|null|undefined)\s*\)"),
     "A failure stays hidden, so it looks like everything worked.",
     "Show a failed state that says what didn't happen."),
]

RISKY_WORDS = ["delete", "remove", "revoke", "transfer", "wire", "pay", "refund", "approve", "grant",
               "lock", "unlock", "disable", "override", "terminate", "export", "share", "publish"]
SAFETY = re.compile(r"\bundo\b|can[’']?t be undone|cannot be undone|DecisionCard|AlertDialog|ConfirmDialog|\bconfirm", re.I)
LOADS = re.compile(r"\bfetch\s*\(|\baxios\b|useQuery\s*\(|useSWR\s*\(")
FAILS = re.compile(r"\b(isError|error|failed|onError|catch)\b", re.I)


def risky_pattern(extra=()):
    words = "|".join(re.escape(w) for w in [*RISKY_WORDS, *extra])
    return re.compile(rf">\s*((?:send \$|(?:{words})\b)[^<{{]{{0,40}})<", re.I)


def files(root):
    found = [root] if root.is_file() else sorted(root.rglob("*"))
    for path in found:
        parts = path.relative_to(root).parts if path != root else ()
        if path.is_symlink() or not path.is_file() or path.suffix not in EXTENSIONS:
            continue
        if SKIP_FILE.search(path.name) or any(p in SKIP_DIRS for p in parts):
            continue
        if path.stat().st_size <= MAX_BYTES:
            yield path


def line_of(text, index):
    return text.count("\n", 0, index) + 1


def scan(text, name, risky):
    found = []

    def add(rule, level, index, harm, fix):
        found.append({"rule": rule, "level": level, "file": name,
                      "line": line_of(text, index), "harm": harm, "fix": fix})

    for rule, level, pattern, harm, fix in LINE_RULES:
        for match in pattern.finditer(text):
            add(rule, level, match.start(), harm, fix)
    if not SAFETY.search(text):
        for match in risky.finditer(text):
            label = " ".join(match.group(1).split())
            add("risky-action", "first", match.start(1),
                f"'{label}' may happen in one tap, with no undo or warning in this file.",
                "If it's easy to undo, offer an undo. If not, show the proof and a safer choice.")
    load = LOADS.search(text)
    if load and not FAILS.search(text):
        add("no-failed-state", "first", load.start(),
            "If loading fails, an empty screen could look like good news.",
            "Add a state that says it couldn't load.")
    return found


def report(found, count):
    lines = ["# Scan results", "",
             f"Read {count} file{'s' if count != 1 else ''} and found {len(found)} thing{'s' if len(found) != 1 else ''} to look into.",
             "This reads text, not behavior. Open each file before you decide."]
    for level, title in (("first", "Look at these first"), ("next", "Look at these next")):
        group = [f for f in found if f["level"] == level]
        if group:
            lines += ["", f"## {title}", ""]
            lines += [f"- **{f['file']}:{f['line']}** ({f['rule']}) {f['harm']} {f['fix']}" for f in group]
    if not found:
        lines += ["", "No matches. That doesn't mean it's safe. Check the five parts by hand."]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Scan UI code for patterns that can put people at risk.")
    parser.add_argument("path", type=Path)
    parser.add_argument("--also", default="", metavar="WORDS",
                        help="more risky button words for your industry, separated by commas")
    parser.add_argument("--json", action="store_true", help="print results as JSON")
    args = parser.parse_args()
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")  # Windows terminals may use another encoding
    risky = risky_pattern([w.strip() for w in args.also.split(",") if w.strip()])
    if not args.path.exists():
        print(f"Can't find {args.path}", file=sys.stderr)
        return 2
    found, count, unread = [], 0, []
    for path in files(args.path):
        name = path.name if path == args.path else path.relative_to(args.path).as_posix()
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            unread.append(name)
            continue
        count += 1
        found += scan(text, name, risky)
    for name in unread:
        print(f"Couldn't read {name}, so it wasn't checked.", file=sys.stderr)
    if not count:
        print("Found no UI files to read, so nothing was checked.", file=sys.stderr)
        return 2
    found.sort(key=lambda f: (f["level"] != "first", f["file"], f["line"]))
    print(json.dumps({"files": count, "unread": unread, "findings": found}, indent=2) if args.json else report(found, count))
    return 0


if __name__ == "__main__":
    sys.exit(main())
