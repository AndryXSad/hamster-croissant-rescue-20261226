#!/usr/bin/env python3
"""Hamster vs. Croissant: The Wordless Rescue.

Writes the entry picture (a tiny bandana-wearing hamster hauling a giant
croissant across a kitchen counter by rope, butter trail behind it) to the
output directory the grader provides. No words in the picture; the strain,
the sweat drops and the absurd scale carry the joke.
"""
import os
import shutil
from pathlib import Path


def check_picture(path: Path) -> None:
    """Fail loudly rather than hand the judge a broken or oversized file."""
    data = path.read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise SystemExit("entry.png is not a PNG")
    if len(data) > 1_048_576:
        raise SystemExit("entry.png is over the 1 MiB gate")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if width > 1024 or height > 1024:
        raise SystemExit(f"entry.png is {width}x{height}, over the 1024 gate")


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    check_picture(source)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    check_picture(target)


if __name__ == "__main__":
    main()
