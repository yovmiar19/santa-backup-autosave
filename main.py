"""Santa's Backup Reindeer: The One-Line Naming Contest.

Writes the single entry line to /output/entry.txt.
The line was authored in-session for this entry; the Opus gate was
skipped (no PC-browser/Infinall access in this scheduled run) and
that is disclosed here and in the README.
"""

from pathlib import Path

LINE = "Autosave: Santa's backup reindeer, quietly saving Christmas every 30 seconds."
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # Guard the brief's limits so a future edit cannot silently break them.
    assert 1 <= len(LINE) <= 160 and LINE.strip() == LINE
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
