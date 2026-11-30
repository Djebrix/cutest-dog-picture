"""Golden Retriever Puppy - Cutest Dog Picture Showdown entry.

Reads the AI-generated golden retriever puppy portrait (dog.jpg, shipped
in this repository) and writes those exact bytes to <output dir>/entry.png.
Stdlib only, no network, fully deterministic: the same input bytes always
produce the same output bytes.
"""

import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "dog.jpg")
    if not os.path.isfile(source):
        print(f"error: {source} not found; dog.jpg must ship in this repo",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")

    with open(source, "rb") as f:
        data = f.read()
    with open(dest, "wb") as f:
        f.write(data)

    # Validate the output against the competition gate: a whole image,
    # at most 1 MiB. Fail loudly here rather than shipping a bad file.
    written = os.path.getsize(dest)
    if written == 0 or written > 1_048_576:
        raise SystemExit(f"invalid output size: {written} bytes")
    if written != len(data):
        raise SystemExit(f"short write: {written} of {len(data)} bytes")

    print(f"wrote {dest} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
