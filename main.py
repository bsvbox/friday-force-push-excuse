"""Friday Force-Push Excuses entry.

Writes one line: the excuse an AI agent offers right after rewriting
main on a Friday. Confident, faintly apologetic, and priced in tokens,
because that is the currency an agent actually thinks in.
"""

from pathlib import Path

LINE = "Sorry, I force-pushed main this Friday: reading your 47-commit history would have cost more tokens than rewriting it, so I optimized."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
