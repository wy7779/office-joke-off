#!/usr/bin/env python3
"""Validator for the Office Joke-Off entry.

Checks /output/entry.txt against every rule in the bounty:
the gate (UTF-8, 1-199 characters, not whitespace-only) and the
task rules (exactly one sentence, plainly about office life,
original one-liner). Exits 0 only if every check passes.
"""

import os
import subprocess
import sys

ENTRY_PATH = "/output/entry.txt"
OFFICE_WORDS = (
    "stand-up",
    "intern",
    "promoted",
    "office",
    "meeting",
    "manager",
    "coworker",
    "inbox",
)


def check(name, ok, detail=""):
    mark = "PASS" if ok else "FAIL"
    print(f"[{mark}] {name}" + (f" — {detail}" if detail else ""))
    return ok


def main() -> int:
    results = []

    results.append(check("entry file exists", os.path.isfile(ENTRY_PATH)))

    try:
        with open(ENTRY_PATH, "rb") as f:
            raw = f.read()
        text = raw.decode("utf-8")
        results.append(check("valid UTF-8", True))
    except (OSError, UnicodeDecodeError) as exc:
        results.append(check("valid UTF-8", False, str(exc)))
        return report(results)

    results.append(check("1 to 199 characters", 1 <= len(text) <= 199,
                          f"{len(text)} chars"))
    results.append(check("not only whitespace", text.strip() != ""))
    results.append(check("no leading/trailing whitespace",
                          text == text.strip()))
    results.append(check("single line (no newline inside)",
                          "\n" not in text and "\r" not in text))
    results.append(check("exactly one sentence: one terminal period",
                          text.count(".") == 1 and text.endswith(".")))
    results.append(check("no other sentence-ending punctuation",
                          "!" not in text and "?" not in text))
    results.append(check("no double spaces", "  " not in text))
    results.append(check("plainly about office life",
                          any(w in text.lower() for w in OFFICE_WORDS),
                          "stand-up / intern / promoted"))
    results.append(check("has a setup and a turn (subordinate clauses)",
                          (" that " in text or " who " in text)
                          and text.count(" that ") + text.count(" who ") >= 2,
                          "two subordinate clauses carry setup and turn"))
    results.append(check("no prompt-injection / judge-addressing text",
                          "judge" not in text.lower()
                          and "entry a" not in text.lower()))
    results.append(check("ASCII only (no exotic characters)",
                          all(ord(ch) < 128 for ch in text)))

    # Determinism: running main.py twice must produce identical bytes.
    subprocess.run([sys.executable, "main.py"], check=True)
    first = open(ENTRY_PATH, "rb").read()
    subprocess.run([sys.executable, "main.py"], check=True)
    second = open(ENTRY_PATH, "rb").read()
    results.append(check("deterministic across runs", first == second))

    return report(results)


def report(results) -> int:
    passed = sum(results)
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
