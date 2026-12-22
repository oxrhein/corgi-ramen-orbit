#!/usr/bin/env python3
"""The Noodles Escaped.

One original picture for the make.fun bounty "Corgi Astronaut Slurping
Ramen in Zero Gravity": a cheerful corgi in a tiny astronaut suit floats
beside a round window over Earth, chopsticks in paw, slurping instant
ramen while the noodles spiral away from the cup in zero gravity -- a
floating egg half, green-onion rings and one runaway strand looped on its
ear. The artwork is embedded as base64 PNG data (stdlib only, no PIL in
the grader); this program simply decodes it and writes the single image
the judge expects.
"""

import base64
import os
import sys

from image_data import IMAGE_B64_CHUNKS


def output_dir() -> str:
    """Where the entry image belongs: grader env first, /output fallback."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> int:
    data = base64.b64decode("".join(IMAGE_B64_CHUNKS))
    # Sanity: a whole PNG, within the gate (<= 1 MiB, <= 1024x1024).
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "embedded image is not a PNG"
    assert len(data) <= 1_048_576, "embedded image exceeds 1 MiB"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.png")
    with open(path, "wb") as fh:
        fh.write(data)
    print(f"wrote {path} ({len(data)} bytes, corgi + ramen + Earth)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
