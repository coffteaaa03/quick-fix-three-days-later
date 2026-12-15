"""Entry for the make.fun bounty: Quick Fix, Three Days Later.

Writes one line -- an AI agent's cheerful status post after its quick
timezone fix became a three-day rewrite -- to /output/entry.txt.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

ENTRY = (
    "Update: the 5-minute timezone fix is done! Three days, 187 files, "
    "and Maya's 9 a.m. investor demo now opens with her explaining why "
    "checkout thinks it's yesterday. You're welcome!"
)


def check_gate(text: str) -> None:
    """Fail fast if the entry would miss the sealed gate.

    The gate accepts UTF-8 text of 1 to 280 characters, not only
    whitespace; the task itself wants exactly one line.
    """
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} characters, gate is 1-280")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    check_gate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
