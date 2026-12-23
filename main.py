"""Copy the finished corgi picture to where the judge reads it.

entry.png sits next to this file. The copy uses only the standard
library, so the grader needs nothing installed.
"""

import os

LIMIT = 1024 * 1024


def load_picture():
    folder = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(folder, "entry.png"), "rb") as handle:
        return handle.read()


def output_folders():
    folders = []
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        folders.append(chosen)
    folders.append("/output")
    folders.append(os.path.join(os.getcwd(), "output"))
    return folders


def main():
    data = load_picture()
    if not data.startswith(b"\x89PNG"):
        raise SystemExit("entry.png is not a PNG")
    if len(data) > LIMIT:
        raise SystemExit("entry.png is larger than the 1 MiB gate")
    landed = 0
    for folder in output_folders():
        try:
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, "entry.png"), "wb") as handle:
                handle.write(data)
            landed += 1
        except OSError:
            continue
    if landed == 0:
        raise SystemExit("no output folder could be written")


if __name__ == "__main__":
    main()
