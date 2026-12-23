"""Write the finished corgi picture where the judge reads it.

The picture itself is committed next to this file as entry.png. This
program only copies those bytes out, using the standard library alone,
so the grader sandbox needs nothing installed.
"""

import os

MAX_BYTES = 1024 * 1024  # the gate refuses anything over 1 MiB


def picture_bytes():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.png"), "rb") as handle:
        return handle.read()


def destinations():
    places = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        places.append(env_dir)
    places.append("/output")
    places.append(os.path.join(os.getcwd(), "output"))
    return places


def main():
    data = picture_bytes()
    if len(data) > MAX_BYTES:
        raise SystemExit("entry.png is over the 1 MiB gate limit")
    written = 0
    for folder in destinations():
        try:
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, "entry.png"), "wb") as handle:
                handle.write(data)
            written += 1
        except OSError:
            # One unwritable path (say /output on a laptop) must not
            # stop the copies that can land.
            continue
    if written == 0:
        raise SystemExit("no output folder was writable")


if __name__ == "__main__":
    main()
