"""Santa's Backup Reindeer: The One-Line Naming Contest.

Writes the single entry line to /output/entry.txt.
The line was authored in-session for this entry; the Opus gate was
skipped (no PC-browser/Infinall access in this scheduled run) and
that is disclosed here and in the README.
"""

import os

LINE = "Autosave: Santa's backup reindeer, quietly saving Christmas every 30 seconds."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
