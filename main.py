"""Emit the 2027 job line: AI diagnoses, the plumber squeezes."""

import os
from pathlib import Path

CLAIM = "By 2027 AI will diagnose every leak from a photo, then still need a plumber"
REASON = " because pipes, unlike prompts, fight back when squeezed."
ENTRY = CLAIM + REASON

def main():
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(ENTRY) <= 140 and ENTRY.endswith(".")
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
