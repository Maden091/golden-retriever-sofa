"""Deliver and validate the Golden Retriever Sofa v3 entry PNG (1280x960).

Pure Python standard library only (no Pillow, no network). Safe to execute from
any working directory (including `/`) and on read-only filesystems.
"""

from __future__ import annotations

import struct
import sys
import zlib
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1280
EXPECTED_HEIGHT = 960
ASSET_NAME = "golden-retriever-sofa.png"
OUTPUT_DIR = Path("/output")


def validate_png(data: bytes) -> tuple[int, int]:
    """Verify PNG signature, IHDR dimensions (1280x960), chunk CRCs, and IEND."""
    if len(data) < 33:
        raise ValueError(f"PNG file too short: {len(data)} bytes")
    if data[:8] != PNG_SIGNATURE:
        raise ValueError("Invalid PNG signature")

    ihdr_len, ihdr_type = struct.unpack(">I4s", data[8:16])
    if ihdr_type != b"IHDR" or ihdr_len != 13:
        raise ValueError(f"Invalid IHDR header: type={ihdr_type!r}, len={ihdr_len}")

    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"Unexpected PNG dimensions: {width}x{height} "
            f"(expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT})"
        )

    offset = 8
    has_idat = False
    saw_iend = False
    while offset < len(data):
        if offset + 12 > len(data):
            raise ValueError(f"Truncated PNG chunk header at offset {offset}")
        chunk_len, chunk_type = struct.unpack(">I4s", data[offset : offset + 8])
        chunk_end = offset + 12 + chunk_len
        if chunk_end > len(data):
            raise ValueError(
                f"Truncated PNG chunk {chunk_type!r} at offset {offset}"
            )
        chunk_body = data[offset + 4 : chunk_end - 4]
        expected_crc = struct.unpack(">I", data[chunk_end - 4 : chunk_end])[0]
        actual_crc = zlib.crc32(chunk_body) & 0xFFFFFFFF
        if actual_crc != expected_crc:
            raise ValueError(
                f"CRC mismatch in {chunk_type!r} chunk at offset {offset}: "
                f"got {actual_crc:#010x}, expected {expected_crc:#010x}"
            )
        if chunk_type == b"IDAT":
            has_idat = True
        offset = chunk_end
        if chunk_type == b"IEND":
            saw_iend = True
            if offset != len(data):
                raise ValueError(f"Trailing {len(data) - offset} bytes after IEND")
            break

    if not has_idat:
        raise ValueError("PNG missing IDAT image data chunk")
    if not saw_iend:
        raise ValueError("PNG missing terminating IEND chunk")
    return width, height


def deliver_png(data: bytes, output_dir: Path = OUTPUT_DIR) -> list[Path]:
    """Write validated PNG bytes to grader output paths when /output exists."""
    written: list[Path] = []
    if not output_dir.is_dir():
        return written

    targets = (
        output_dir / "entry.png",
        output_dir / ASSET_NAME,
    )
    for target in targets:
        try:
            target.write_bytes(data)
            written.append(target)
        except OSError as exc:
            print(f"Warning: could not write {target}: {exc}", file=sys.stderr)
    return written


def main() -> int:
    asset_path = Path(__file__).resolve().parent / ASSET_NAME
    if not asset_path.is_file():
        print(f"Error: bundled asset not found: {asset_path}", file=sys.stderr)
        return 1

    try:
        data = asset_path.read_bytes()
        width, height = validate_png(data)
    except (OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    written = deliver_png(data)

    if written:
        destinations = ", ".join(str(p) for p in written)
        print(f"Delivered {ASSET_NAME} ({width}x{height}, {len(data)} bytes) -> {destinations}")
    else:
        print(f"Validated {ASSET_NAME} ({width}x{height}, {len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
