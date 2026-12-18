#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty to /output/entry.txt."""

import os
import sys
from pathlib import Path

ENTRY_LINE = (
    "I scheduled a meeting with myself to remember this meeting, "
    "and then I stood us both up."
)

DEFAULT_OUTPUT_PATH = "/output/entry.txt"


def resolve_output_path() -> Path:
    """Return the OUTPUT_PATH override, ignoring an empty/blank value."""
    override = os.environ.get("OUTPUT_PATH", "").strip()
    return Path(override) if override else Path(DEFAULT_OUTPUT_PATH)


def write_entry(output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_LINE + "\n", encoding="utf-8")


def main() -> int:
    output_path = resolve_output_path()
    try:
        write_entry(output_path)
    except OSError as exc:
        print(f"error: could not write entry to {output_path}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
