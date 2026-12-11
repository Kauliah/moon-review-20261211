"""One Line: The Moon's Review of Earth — make.fun bounty entry.

Writes a single line, in the Moon's voice reviewing Earth, to
entry.txt inside the output directory named by the MAKEFUN_OUTPUT_DIR
environment variable (default: /output).
"""

import os

# The Moon really is receding from Earth by about 3.8 centimeters a
# year, even as its gravity keeps pulling the tides — the review
# turns that slow, measured drift into a breakup line.
LINE = (
    "Four billion years pulling your tides, and still I drift "
    "3.8 centimeters farther each year — Earth, even your Moon "
    "needs space."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
