"""Write the one-line worst-advice entry to entry.txt.

Python standard library only. The grader runs this as
``python3 -P -s main.py``; the output directory comes from
MAKEFUN_OUTPUT_DIR when set, otherwise /output.
"""

import os
import sys

LINE = (
    "'Just give her your phone for a minute': "
    "she ordered 47 rubber ducks and FaceTimed my boss."
)


def validate(line: str) -> None:
    """Enforce the competition gate and the joke's required beats."""
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line must be 1-140 characters, got {len(line)}")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("line must be a single line with no tabs")
    if line != line.strip() or "  " in line:
        raise ValueError("line must have no edge or double whitespace")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    # The quoted advice has to read as advice that was followed, and the
    # damage has to land in the final words for the punch to work.
    for marker in (
        "Just give her your phone for a minute",
        "47 rubber ducks",
        "FaceTimed my boss.",
    ):
        if marker not in line:
            raise ValueError(f"missing required beat: {marker!r}")
    if not line.endswith("FaceTimed my boss."):
        raise ValueError("punchline must end the line")
    # Structure check added after the first local run: the advice must be
    # a quoted clause before the colon, the consequence after it, so the
    # line cannot drift into a plain statement with no advice in it.
    advice, sep, consequence = line.partition("': ")
    if not sep or not advice.startswith("'Just give her"):
        raise ValueError("line must open with the quoted advice")
    if "ordered" not in consequence or "boss" not in consequence:
        raise ValueError("consequence must name the order and the boss")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
