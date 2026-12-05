"""Publish the one-line gold-vs-Bitcoin verdict.

The finished line lives in entry.txt beside this file. When the
grader runs this program, it copies those exact bytes into
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), so the judged
text is byte-for-byte the text in this repository.

Standard library only: no third-party imports, no network, no
clock, no randomness -- the run is fully deterministic.
"""

import os
from pathlib import Path


def source_path() -> Path:
    """Path of the entry text shipped next to this script."""
    return Path(__file__).resolve().parent / "entry.txt"


def output_dir() -> Path:
    """Grader output directory, or /output when unset."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy entry.txt byte-for-byte into the output directory.

    Fail fast when the entry breaks the sealed scorer's gate (RULES.txt:
    one line, 1 to 140 characters, not only white space).
    """
    payload = source_path().read_bytes()
    text = payload.decode("utf-8")
    line = text[:-1] if text.endswith("\n") else text
    if not 1 <= len(line) <= 140 or "\n" in line or not line.strip():
        raise SystemExit("entry fails the 1-140 single-line gate")
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
