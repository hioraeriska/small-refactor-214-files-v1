"""Small Refactor, 214 Files, One Line — entry program.

Writes a single commit-message line to /output/entry.txt.
The line is a deadpan commit subject from an AI agent whose
"small refactor" quietly touched 214 files.
"""

import os

LINE_HEAD = "refactor: just a quick rename, 214 files, +9,412/-9,408, "
LINE_TAIL = "net four lines, huge win"
LINE = LINE_HEAD + LINE_TAIL


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
