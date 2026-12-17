#!/usr/bin/env python3
"""Write the entry line for the make.fun pillow text contest."""

from pathlib import Path

LINE = (
    "I held your head for six hours and you drooled on me twice. "
    "The crumbs are the only thing holding us together."
)
LIMIT = 140
OUTPUT_DIRS = (Path("/output"), Path("output"))


def write_entry(line: str) -> Path:
    failure = None
    for folder in OUTPUT_DIRS:
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(line, encoding="utf-8")
            return target
        except OSError as exc:
            failure = exc
    raise SystemExit(f"could not write entry.txt: {failure}")


def main() -> None:
    if len(LINE) > LIMIT:
        raise SystemExit(f"line is {len(LINE)} characters, over the {LIMIT} cap")
    if not LINE.endswith("."):
        raise SystemExit("line must end with a period")
    target = write_entry(LINE)
    print(f"line: {LINE}")
    print(f"characters: {len(LINE)}")
    print(f"written to: {target}")


if __name__ == "__main__":
    main()
