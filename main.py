#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard.

Copy-only entrypoint: the artwork lives in art/entry.png next to this
file and is copied verbatim to /output/entry.png. Stdlib only, no
external binaries, no image re-encoding, so the output is byte-for-byte
identical on every run.
"""

import os
import struct
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "art", "entry.png")
DEFAULT_OUTPUT = "/output/entry.png"
MAX_BYTES = 1024 * 1024  # 1 MiB gate
MAX_SIDE = 1024  # 1024x1024 gate
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def read_artwork(path: str) -> bytes:
    """Read the artwork and check the gate limits from its own bytes.

    Parses the PNG IHDR chunk directly (width/height are big-endian
    uint32s right after the signature, chunk length and "IHDR"), so no
    imaging library or external binary is needed in the grader image.
    """
    with open(path, "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        raise ValueError(f"artwork is {len(data)} bytes, over the 1 MiB gate")
    if not data.startswith(PNG_SIGNATURE) or data[12:16] != b"IHDR":
        raise ValueError("artwork is not a PNG with an IHDR first chunk")
    width, height = struct.unpack(">II", data[16:24])
    if not (0 < width <= MAX_SIDE and 0 < height <= MAX_SIDE):
        raise ValueError(f"artwork is {width}x{height}, over the 1024x1024 gate")
    return data


def write_output(output: str, data: bytes) -> None:
    """Write via a temp file in the target directory, then rename.

    The rename keeps /output/entry.png whole even if the run is cut
    short. Only the written file gets chmod 0644; the output directory
    itself is never chmodded (it may be a root-owned mount point).
    """
    parent = os.path.dirname(os.path.abspath(output))
    os.makedirs(parent, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=parent, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
        os.chmod(tmp, 0o644)
        os.replace(tmp, output)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise
    os.chmod(output, 0o644)


def main() -> int:
    output = os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)
    if len(sys.argv) > 1:
        output = sys.argv[1]

    if not os.path.isfile(SOURCE):
        print(f"missing artwork: {SOURCE}", file=sys.stderr)
        return 1
    try:
        data = read_artwork(SOURCE)
    except (OSError, ValueError) as exc:
        print(f"invalid artwork: {exc}", file=sys.stderr)
        return 1

    write_output(output, data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
