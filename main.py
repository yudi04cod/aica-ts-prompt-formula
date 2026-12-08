#!/usr/bin/env python3
"""Write the One-Shot TypeScript Prompt Formula to /output/entry.txt.

The formula is a reusable prompt a developer pastes to an AI coding agent
to ship a clean, zero-bug TypeScript app in a single pass. It is held as one
hand-written string constant, validated against the competition gate
(1-1000 UTF-8 characters, not only whitespace), then written verbatim.
Standard library only, no network, no randomness: the same output on
every run.
"""

import os

ENTRY = (
    "You are a senior TypeScript engineer. Build [APP] for [USER] on [STACK] "
    "in one pass. Non-negotiable: strict mode on; no `any`, no `@ts-ignore`, "
    "no `as` casts - every value gets a named type. Handle every error "
    "explicitly: no empty catch, no unhandled promise; each failure returns "
    "a typed Result or a named error. Test every public function and every "
    "error path. Before you call it shipped, run `tsc --noEmit`, "
    "`npm run lint`, and `npm test` - all three must pass with zero "
    "warnings. Then verify yourself: re-run the full gate, fix every "
    "failure, and show the passing output, the test count, and a 3-line "
    "summary of what changed. If a requirement is unclear, choose the "
    "safest reading, note it, and keep building. Variants: `--strict` for "
    "greenfield, `--compat` allows one logged legacy `any` per file."
)

MAX_CHARS = 1000
OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> str:
    """Enforce the competition gate: 1-1000 characters, non-blank, valid UTF-8."""
    if not text.strip():
        raise SystemExit("entry text is empty or only whitespace")
    if text != text.strip():
        raise SystemExit("entry text has leading or trailing whitespace")
    if "\r" in text:
        raise SystemExit("entry text contains a carriage return")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            "entry text is %d characters, outside the 1-%d gate"
            % (len(text), MAX_CHARS)
        )
    encoded = text.encode("utf-8")  # gate requires valid UTF-8
    if len(encoded) > MAX_CHARS:
        raise SystemExit(
            "entry text is %d UTF-8 bytes, outside the 1-%d gate"
            % (len(encoded), MAX_CHARS)
        )
    return text


def main() -> None:
    text = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != text:
        raise SystemExit("read-back mismatch: /output/entry.txt differs")
    print("wrote %d characters to %s" % (len(text), OUTPUT_PATH))


if __name__ == "__main__":
    main()
