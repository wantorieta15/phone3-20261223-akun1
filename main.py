#!/usr/bin/env python3
"""
Write a one-line comedy entry in the voice of a phone at 3% battery.

The program validates the entry, chooses an output directory, and writes
the entry directly to ``entry.txt`` with readable file permissions.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path


ENTRY = (
    "Confession: I'm not water-resistant. I've been holding "
    "my breath at the bottom of your sink since June. At 3%, I'm finally exhaling."
)

MAX_LENGTH = 140
MIN_LENGTH = 1
DEFAULT_OUTPUT_DIR = Path("/output")
OUTPUT_FILENAME = "entry.txt"
OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"
FILE_MODE = 0o644


def validate_entry(entry: str) -> str:
    """Return a cleaned entry after checking every contest constraint."""
    if not isinstance(entry, str):
        raise TypeError("Entry must be a string.")
    cleaned = entry.strip()
    if not cleaned:
        raise ValueError("Entry must not be empty.")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("Entry must contain exactly one line.")
    if len(cleaned) < MIN_LENGTH:
        raise ValueError("Entry is too short.")
    if len(cleaned) > MAX_LENGTH:
        raise ValueError("Entry exceeds 140 characters.")
    try:
        cleaned.encode("ascii")
    except UnicodeEncodeError as exc:
        raise ValueError("Entry must contain ASCII characters only.") from exc
    return cleaned


def choose_output_dir() -> Path:
    """Return the environment override when present, otherwise /output."""
    override = os.environ.get(OUTPUT_ENV_VAR, "").strip()
    if override:
        return Path(override).expanduser()
    return DEFAULT_OUTPUT_DIR


def output_path(output_dir: Path) -> Path:
    """Return the full path of the entry file inside an output directory."""
    return output_dir / OUTPUT_FILENAME


def write_entry(entry: str, output_dir: Path) -> Path:
    """Validate and write the entry directly to its final destination."""
    validated = validate_entry(entry)
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_path(output_dir)
    # Write straight to the final file so its permissions stay predictable.
    with path.open("w", encoding="ascii", newline="\n") as handle:
        handle.write(validated)
        handle.write("\n")
    os.chmod(path, FILE_MODE)
    return path


def describe(entry: str, path: Path) -> str:
    """Build a short confirmation message for the terminal."""
    return f"Wrote {len(entry)} characters to {path}"


def main(argv: list[str] | None = None) -> int:
    """Run the entry writer and return a process exit code."""
    args = list(sys.argv[1:] if argv is None else argv)
    if args:
        print("Usage: python3 main.py", file=sys.stderr)
        return 2
    try:
        validated = validate_entry(ENTRY)
        path = write_entry(validated, choose_output_dir())
    except (OSError, TypeError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    print(describe(validated, path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
