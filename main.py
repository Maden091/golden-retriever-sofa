#!/usr/bin/env python3
"""Entrypoint for the Golden Retriever Sofa Denial visual bounty entry.

Validates the bundled 1280x960 PNG artwork using Python standard library only
and best-effort copies it into standard grader output directories.
"""

from __future__ import annotations

import os
import struct
import sys
import zlib
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1280
EXPECTED_HEIGHT = 960
ASSET_NAME = "golden-retriever-sofa.png"
CHANNELS_BY_COLOR_TYPE = {
    0: (1, {1, 2, 4, 8, 16}),
    2: (3, {8, 16}),
    3: (1, {1, 2, 4, 8}),
    4: (2, {8, 16}),
    6: (4, {8, 16}),
}


def validate_png(data: bytes) -> tuple[int, int]:
    """Validate PNG signature, IHDR metadata, chunk CRCs, IDAT zlib stream, and IEND."""
    if len(data) < len(PNG_SIGNATURE) + 12 or data[:8] != PNG_SIGNATURE:
        raise ValueError("Invalid PNG signature")

    offset = 8
    total = len(data)
    width = 0
    height = 0
    bit_depth = 0
    color_type = 0
    interlace = 0
    saw_ihdr = False
    idat_chunks: list[bytes] = []
    saw_iend = False

    while offset < total:
        if offset + 12 > total:
            raise ValueError("Truncated PNG chunk header")

        length = struct.unpack(">I", data[offset : offset + 4])[0]
        chunk_type = data[offset + 4 : offset + 8]
        data_start = offset + 8
        data_end = data_start + length
        crc_end = data_end + 4

        if crc_end > total:
            raise ValueError(f"Truncated PNG chunk: {chunk_type!r}")

        chunk_data = data[data_start:data_end]
        stored_crc = struct.unpack(">I", data[data_end:crc_end])[0]
        computed_crc = zlib.crc32(chunk_type + chunk_data) & 0xFFFFFFFF
        if stored_crc != computed_crc:
            raise ValueError(f"CRC mismatch in chunk {chunk_type!r}")

        if not saw_ihdr:
            if chunk_type != b"IHDR" or length != 13:
                raise ValueError("First chunk must be a 13-byte IHDR")
            width, height, bit_depth, color_type, compression, filter_method, interlace = (
                struct.unpack(">IIBBBBB", chunk_data)
            )
            if width != EXPECTED_WIDTH or height != EXPECTED_HEIGHT:
                raise ValueError(
                    f"Expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}, got {width}x{height}"
                )
            if color_type not in CHANNELS_BY_COLOR_TYPE:
                raise ValueError(f"Unsupported PNG color type: {color_type}")
            _, valid_depths = CHANNELS_BY_COLOR_TYPE[color_type]
            if bit_depth not in valid_depths:
                raise ValueError(
                    f"Invalid bit depth {bit_depth} for color type {color_type}"
                )
            if compression != 0 or filter_method != 0 or interlace not in (0, 1):
                raise ValueError("Invalid IHDR compression, filter, or interlace field")
            saw_ihdr = True
        elif chunk_type == b"IHDR":
            raise ValueError("Duplicate IHDR chunk")
        elif chunk_type == b"IDAT":
            if length > 0:
                idat_chunks.append(chunk_data)
        elif chunk_type == b"IEND":
            if length != 0:
                raise ValueError("IEND chunk must have zero length")
            saw_iend = True
            offset = crc_end
            break

        offset = crc_end

    if not saw_ihdr:
        raise ValueError("Missing IHDR chunk")
    if not idat_chunks:
        raise ValueError("Missing non-empty IDAT chunk")
    if not saw_iend:
        raise ValueError("Missing IEND chunk")
    if offset != total:
        raise ValueError("Unexpected trailing bytes after IEND")

    try:
        raw_scanlines = zlib.decompress(b"".join(idat_chunks))
    except zlib.error as exc:
        raise ValueError(f"Corrupted IDAT zlib stream: {exc}") from exc

    if interlace == 0:
        channels, _ = CHANNELS_BY_COLOR_TYPE[color_type]
        bits_per_row = width * channels * bit_depth
        expected_len = height * (1 + (bits_per_row + 7) // 8)
        if len(raw_scanlines) != expected_len:
            raise ValueError(
                f"Unexpected decompressed IDAT size: got {len(raw_scanlines)}, expected {expected_len}"
            )

    return width, height


def best_effort_write(target_dir: Path, data: bytes, source_path: Path) -> list[Path]:
    """Copy artwork into target_dir as entry.png and golden-retriever-sofa.png."""
    written: list[Path] = []
    try:
        target_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        return written

    resolved_source = source_path.resolve()
    for filename in ("entry.png", ASSET_NAME):
        dest = target_dir / filename
        try:
            if dest.resolve() == resolved_source:
                continue
            dest.write_bytes(data)
            written.append(dest)
        except OSError:
            continue
    return written


def main() -> int:
    asset_path = Path(__file__).resolve().parent / ASSET_NAME
    try:
        data = asset_path.read_bytes()
        width, height = validate_png(data)
    except (OSError, ValueError) as exc:
        print(f"Error validating {asset_path}: {exc}", file=sys.stderr)
        return 1

    output_dirs: list[Path] = [Path("/output")]
    env_output = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_output:
        env_path = Path(env_output)
        if env_path not in output_dirs:
            output_dirs.append(env_path)

    written: list[Path] = []
    for out_dir in output_dirs:
        written.extend(best_effort_write(out_dir, data, asset_path))

    print(f"Validated {asset_path.name} ({width}x{height}, {len(data)} bytes)")
    for path in written:
        print(f"Wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
