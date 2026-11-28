"""The Printer Finally Answers: write the office printer's one-line comeback.

The program writes a single line of text (1 to 240 characters) to
/output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt when that
environment variable is set. Pure standard library, deterministic.
"""

import os
import sys

ENTRY_LINE = (
    "I fed you 41,208 pages without a single complaint, "
    "and one thump makes me the unreliable one."
)

MAX_CHARS = 240


def validate(line):
    """Return the line if it passes the gate, else raise ValueError.

    The gate requires a single non-blank line of 1 to 240 characters
    with no leading or trailing white space.
    """
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing white space")
    if len(line) < 1 or len(line) > MAX_CHARS:
        raise ValueError("entry must be 1 to 240 characters")
    line.encode("utf-8")
    return line


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main():
    line = validate(ENTRY_LINE)
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
