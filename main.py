#!/usr/bin/env python3
"""Emit TOD's Wisp Open golf card (picture.jpg) as entry.png.

The finished card ships beside this script as picture.jpg. Before
anything is written, the image is validated from its own JPEG header:
exactly 1024x1024 and at most 1 MiB. The bytes are then copied
atomically (temp file in the destination directory, mode 0644 set
before the rename) to $ENTRY_OUTPUT if set, else
$MAKEFUN_OUTPUT_DIR/entry.png, else /output/entry.png.

Standard library only. No image data is embedded in this file.
Deterministic: the output is byte-identical to picture.jpg.
"""

import os
import struct
import sys
from pathlib import Path

EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024  # 1 MiB gate

# Start-of-frame markers carry the dimensions. 0xC4 (DHT), 0xC8 (JPG)
# and 0xCC (DAC) sit in the same numeric range but are not SOF.
SOF_MARKERS = frozenset(range(0xC0, 0xD0)) - {0xC4, 0xC8, 0xCC}
# Markers with no length field and no payload.
STANDALONE_MARKERS = frozenset({0x01, 0xD8}) | frozenset(range(0xD0, 0xD8))


def jpeg_dimensions(data: bytes) -> tuple[int, int]:
    """Parse (width, height) from the JPEG start-of-frame segment.

    Walks the marker stream properly: skips 0xFF fill bytes before a
    marker, honours each segment's declared length, and stops at the
    start-of-scan, after which entropy-coded data may contain byte
    pairs that merely look like markers.
    """
    if len(data) < 4 or data[0] != 0xFF or data[1] != 0xD8:
        raise ValueError("picture.jpg does not start with a JPEG SOI marker")
    pos = 2
    while pos < len(data):
        if data[pos] != 0xFF:
            raise ValueError(f"expected JPEG marker at offset {pos}")
        # Skip the marker prefix plus any 0xFF fill bytes.
        while pos < len(data) and data[pos] == 0xFF:
            pos += 1
        if pos >= len(data):
            break
        marker = data[pos]
        pos += 1
        if marker == 0x00:  # stuffed byte, not a marker
            continue
        if marker in STANDALONE_MARKERS:
            continue
        if pos + 2 > len(data):
            raise ValueError("truncated JPEG segment length")
        length = struct.unpack_from(">H", data, pos)[0]
        if length < 2 or pos + length > len(data):
            raise ValueError("JPEG segment length runs past end of file")
        if marker in SOF_MARKERS:
            if length < 7:
                raise ValueError("short JPEG start-of-frame segment")
            # Payload: precision(1), height(2), width(2), components(1)...
            height, width = struct.unpack_from(">HH", data, pos + 3)
            return width, height
        if marker == 0xDA:  # start of scan: no SOF before image data
            break
        pos += length
    raise ValueError("no JPEG start-of-frame segment found")


def load_card() -> bytes:
    """Read picture.jpg beside this script and enforce the image gate."""
    source = Path(__file__).resolve().parent / "picture.jpg"
    data = source.read_bytes()
    if not data:
        raise ValueError("picture.jpg is empty")
    if len(data) > MAX_BYTES:
        raise ValueError(
            f"picture.jpg is {len(data)} bytes, over the {MAX_BYTES}-byte gate"
        )
    width, height = jpeg_dimensions(data)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"picture.jpg is {width}x{height}, "
            f"expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )
    return data


def output_path() -> Path:
    """Resolve where the card goes, most specific setting first."""
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return Path(explicit)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return Path(out_dir) / "entry.png"
    return Path("/output/entry.png")


def write_atomically(dest: Path, data: bytes) -> None:
    """Write data to dest via a same-directory temp file + rename.

    The temp name carries the PID so concurrent runs cannot clobber
    each other's partial file, the mode is fixed at 0644 before the
    rename (so the destination never appears with looser or tighter
    permissions), and the temp file is removed if anything fails.
    """
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_name(f".{dest.name}.{os.getpid()}.tmp")
    try:
        with open(tmp, "wb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp, 0o644)
        if tmp.stat().st_size != len(data):
            raise OSError("short write while emitting the card")
        os.replace(tmp, dest)
    except BaseException:
        tmp.unlink(missing_ok=True)
        raise


def main() -> int:
    data = load_card()
    write_atomically(output_path(), data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
