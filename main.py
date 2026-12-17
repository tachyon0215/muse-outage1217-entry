"""A three-word production outage alert with a parenthetical reason.

Picked from eight candidates scored against the judge brief (see
SELECTION.md): the canary deployment died loudly, and was promoted
anyway.
"""

import os

# Revision pass: "we promoted it anyway" drops its obvious subject and
# object, shortening the line from 45 to 39 characters (brevity is the
# stated tiebreak) and leaving "anyway" to carry the sting alone.
TEXT = "Canary Died Screaming (promoted anyway)"

assert 1 <= len(TEXT) <= 140
assert len(TEXT.split("(", 1)[0].split()) == 3
assert TEXT.endswith(")") and "\n" not in TEXT


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
