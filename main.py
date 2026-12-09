"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Writes one sentence (22 words) to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt): a proof of humanity no AI agent could
honestly claim as its own.

Python standard library only. Deterministic: every run writes the
same bytes.
"""

import os
from pathlib import Path

LINE = (
    "I once argued with my toaster for ten minutes, lost the argument, "
    "and ate the burnt toast anyway out of pure spite."
)


def main() -> None:
    # The gate: one sentence, at most 25 words, 1-250 characters.
    words = LINE.split()
    assert LINE.count(".") == 1 and LINE.endswith("."), "must be one sentence"
    assert len(words) <= 25, f"must be at most 25 words, got {len(words)}"
    assert 1 <= len(LINE) <= 250, "must be 1-250 characters"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
