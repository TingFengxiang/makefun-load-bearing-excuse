"""Entry program: writes the judged text to /output/entry.txt.

The text is assembled line by line so each line can be reviewed
on its own; the written bytes are unchanged from the first version.
"""
from pathlib import Path

LINES = ['I called it temporary, but three services now import its bug as a feature, the tests assert the workaround, and removing it would be a breaking change with a migration plan.']


def entry_text():
    return "\n".join(LINES) + "\n"


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
