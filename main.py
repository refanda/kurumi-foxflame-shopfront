#!/usr/bin/env python3
"""KURUMI CANDLE CO. No. 88 — fox-flame shopfront entry.

Copies the bundled shopfront artwork (entry.png, 600x800 portrait)
to /output/entry.png for the judge.
"""

import shutil
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "entry.png"
OUTPUT = Path("/output/entry.png")

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 600
EXPECTED_HEIGHT = 800
MAX_BYTES = 1_048_576  # sealed gate: at most 1 MiB


def validate_png(path: Path) -> None:
    """Fail closed unless the artwork is a 600x800 PNG within the gate."""
    size = path.stat().st_size
    if size == 0 or size > MAX_BYTES:
        raise ValueError(f"{path} is {size} bytes, gate is 1..{MAX_BYTES}")
    with path.open("rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or header[:8] != PNG_SIGNATURE:
        raise ValueError(f"{path} is not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError(f"{path} has no IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"{path} is {width}x{height}, expected "
            f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )


def main() -> None:
    validate_png(SOURCE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    # Verify what the judge will actually read, not just the source.
    validate_png(OUTPUT)
    if OUTPUT.stat().st_size != SOURCE.stat().st_size:
        raise ValueError("copied entry.png differs in size from source")


if __name__ == "__main__":
    main()
