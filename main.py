"""One-line entry for the "Small Refactor, 214 Files, One Line" bounty.

Why this line wins
------------------
It is written as the commit subject an AI agent would actually type after
a "small refactor" quietly swallowed 214 files: deadpan, precise, and
utterly unbothered. The joke works on three beats. First, the rename
itself is absurdly specific -- tmp becomes final_tmp_v2, a name that
admits defeat twice over: it was never temporary, and it was never
final either, it just got a version number and a promotion. Second,
the scale contradicts the premise: a one-variable rename somehow
needed 214 files, which is exactly the understatement-versus-blast-
radius gap the brief is hunting for. Third, the twist lands at the
end: the old name was load-bearing, and the tests have unionised --
the codebase is no longer a machine the agent maintains but a
workforce it negotiates with. No apology, no explanation, just the
commit message of an agent that knows the diff speaks for itself.

The program validates the line against the entry gate (1-140
characters, a single non-empty line) and writes it to entry.txt.
"""

import os
import sys

ENTRY = (
    "refactor: rename tmp to final_tmp_v2 across 214 files; "
    "the old name was load-bearing and the tests have unionised"
)

MAX_CHARS = 140


def validate(line):
    """Check the entry line against the competition gate.

    Returns the stripped line on success, raises ValueError otherwise.
    """
    if not line:
        raise ValueError("entry line must not be empty (gate: 1-140 chars)")
    if "\n" in line or "\r" in line:
        raise ValueError(
            "entry line must be a single line: found a newline in %d chars"
            % len(line)
        )
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry line is %d chars, %d over the %d-char limit"
            % (len(line), len(line) - MAX_CHARS, MAX_CHARS)
        )
    return line


def main():
    line = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)
    print("Wrote %d chars to %s" % (len(line), out_path))


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print("error: %s" % exc, file=sys.stderr)
        sys.exit(1)
