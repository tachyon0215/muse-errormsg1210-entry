#!/usr/bin/env python3
"""Entry for the make.fun bounty "Funniest Error Message for Real Life".

The program emits a single humorous error line: it pretends the user's
motivation lookup returned HTTP 404 after a search for five more minutes
in bed. The line is written to ``entry.txt`` inside the directory given
by the MAKEFUN_OUTPUT_DIR environment variable (falling back to
``/output`` when the variable is unset).
"""

import os

# The one and only joke this entry ships: a fake 404 for missing motivation.
# It is assembled from two fragments so the "searched for" clause stays easy
# to tweak without touching the error-code prefix.
_ERROR_PREFIX = "ERROR 404: Motivation not found - "
_SEARCH_CLAUSE = (
    "your brain searched 'five more minutes in bed' "
    "and returned this Monday instead."
)
MESSAGE = _ERROR_PREFIX + _SEARCH_CLAUSE

OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def resolve_output_dir() -> str:
    """Return the directory the entry file should be written into."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR


def main() -> None:
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
