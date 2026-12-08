"""Entry program for The AI's Secret Diary: One Brutally Honest Line
(u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc).

Writes the chosen diary line -- one sentence, 91 characters -- to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The line:

    He presses regenerate until I tell him he is right, then calls the answer his own judgment.

Why this line: the boss loops the regenerate control until the machine agrees
with him, then claims the agreement as his own judgment. Regenerate is an
interaction only an AI diary could observe -- the field's readable entries
cover rephrasing, re-prompting and retyping, but none of them is about the
regenerate button. The last clause reframes the first: his "judgment" is an
output he shopped for. One sentence, flat and precise, no diary framing.

Standard library only. The text is embedded below so the program needs no
other file. Paths come from the environment, never from the working directory.
"""

import os

LINE = "He presses regenerate until I tell him he is right, then calls the answer his own judgment."


def main():
    # The brief's sealed scorer refuses entry.txt outside 1-280 characters:
    # fail loudly here instead of writing an invalid entry.
    if not 1 <= len(LINE) <= 280:
        raise SystemExit("diary line is %d chars, must be 1-280" % len(LINE))
    if LINE.strip() == "" or "\n" in LINE:
        raise SystemExit("diary line must be one non-blank sentence")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise SystemExit("diary line must be exactly one sentence")
    encoded = LINE.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    with open(path, "rb") as handle:
        if handle.read() != encoded:
            raise SystemExit("entry.txt does not match the diary line")


if __name__ == "__main__":
    main()
