#!/usr/bin/env python3
"""Copy the committed entry image to the make.fun output locations."""
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def destinations():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield Path(env_dir) / "entry.png"
    yield Path("/output/entry.png")
    yield Path.cwd() / "output" / "entry.png"


def main():
    data = SOURCE.read_bytes()
    # Gate check: whole PNG, at most 1 MiB. Fail loudly rather than
    # shipping a truncated or oversized picture to the judge.
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise SystemExit("entry.png is not a PNG")
    if len(data) > 1_048_576:
        raise SystemExit("entry.png exceeds the 1 MiB limit")
    written = []
    for dest in destinations():
        try:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
            written.append(str(dest))
        except OSError:
            continue
    if not written:
        raise SystemExit("could not write entry.png to any output location")
    print("wrote " + ", ".join(written))


if __name__ == "__main__":
    main()
