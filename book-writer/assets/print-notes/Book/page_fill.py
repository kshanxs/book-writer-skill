#!/usr/bin/env python3
"""Page-fill check for a Typst book built on template.typ. Standard library only.

Renders every page to a small PNG with Typst, measures how far down the text area the
content reaches, maps each page to its topic and flags:

  SPILL  a topic's last page holds only a few carried-over lines
  SHORT  a topic's last page ends well above the bottom margin
  GAP    a page inside a topic ends early, because a block that cannot split
         (question box, figure, table row) was pushed to the next page
  BLANK  a page with nothing on it

Cover and contents pages, and pages marked with #nofill() in the text, are not checked.

  python3 Book/page_fill.py Book/main.typ [--root .] [--min 0.8] [--spill 0.25] [--budget 40]

Exit codes: 0 no problems, 1 problems found or over budget, 2 Typst missing or the build failed.
"""

import argparse
import json
import shutil
import struct
import subprocess
import sys
import tempfile
import zlib
from pathlib import Path

ADVICE = {
    "SPILL": "trim wordy lines in the topic, or add enough real content to make the extra page worth it",
    "SHORT": "add a question, worked example, comparison table or one-liners that belong to this topic, or trim it",
    "GAP": "a block that cannot split was pushed to the next page: shorten it, narrow a figure slightly or move it within its own answer",
    "BLANK": "remove the empty page (usually a forced page break)",
}


def decode_png(data):
    """Return (width, height, rows) where each row is a list of 0-255 luminance values."""
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    pos, idat, palette, header = 8, bytearray(), None, None
    while pos < len(data):
        length, kind = struct.unpack(">I4s", data[pos:pos + 8])
        chunk = data[pos + 8:pos + 8 + length]
        pos += 12 + length
        if kind == b"IHDR":
            header = struct.unpack(">IIBBBBB", chunk)
        elif kind == b"PLTE":
            palette = [tuple(chunk[i:i + 3]) for i in range(0, len(chunk), 3)]
        elif kind == b"IDAT":
            idat += chunk
        elif kind == b"IEND":
            break
    width, height, depth, color, _, _, interlace = header
    channels = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}.get(color)
    if depth != 8 or interlace or channels is None:
        raise ValueError(f"unsupported PNG (bit depth {depth}, colour type {color}, interlace {interlace})")
    raw = zlib.decompress(bytes(idat))
    stride = width * channels
    previous = bytearray(stride)
    rows = []
    for y in range(height):
        start = y * (stride + 1)
        kind, line = raw[start], bytearray(raw[start + 1:start + 1 + stride])
        for i in range(stride):
            left = line[i - channels] if i >= channels else 0
            up = previous[i]
            if kind == 1:
                line[i] = (line[i] + left) & 255
            elif kind == 2:
                line[i] = (line[i] + up) & 255
            elif kind == 3:
                line[i] = (line[i] + ((left + up) >> 1)) & 255
            elif kind == 4:
                corner = previous[i - channels] if i >= channels else 0
                guess = left + up - corner
                pa, pb, pc = abs(guess - left), abs(guess - up), abs(guess - corner)
                line[i] = (line[i] + (left if pa <= pb and pa <= pc else up if pb <= pc else corner)) & 255
        previous = line
        rows.append(luminance(line, color, channels, palette))
    return width, height, rows


def luminance(line, color, channels, palette):
    values = []
    for x in range(0, len(line), channels):
        if color == 3:
            r, g, b = palette[line[x]]
            alpha = 255
        elif color in (0, 4):
            r = g = b = line[x]
            alpha = line[x + 1] if color == 4 else 255
        else:
            r, g, b = line[x], line[x + 1], line[x + 2]
            alpha = line[x + 3] if color == 6 else 255
        grey = (299 * r + 587 * g + 114 * b) // 1000
        values.append((grey * alpha + 255 * (255 - alpha)) // 255)
    return values


def page_fill(rows, top, bottom, dark=200, min_pixels=2):
    """Fraction of the text area, between `top` and `bottom` rows, that the content reaches."""
    last = None
    for y in range(top, bottom):
        if sum(1 for value in rows[y] if value < dark) > min_pixels:
            last = y
    return 0.0 if last is None else round((last + 1 - top) / (bottom - top), 2)


def classify(fills, markers, nofill, minimum=0.8, spill=0.25):
    """Return one (page, fill, topic, flag) row per page. `fills` maps page number to fill."""
    starts = {}
    for marker in markers:
        starts.setdefault(marker["page"], []).append(marker["title"])
    owners = sorted(starts)
    last_page = max(fills)
    report = []
    for page in sorted(fills):
        fill = fills[page]
        owner = max((start for start in owners if start <= page), default=None)
        topic = " / ".join(starts[owner]) if owner else ""
        following = [start for start in owners if start > page]
        end = (following[0] - 1) if following else last_page
        flag = ""
        if page in nofill or owner is None:
            flag = "skip"
        elif fill == 0:
            flag = "BLANK"
        elif page < end and fill < minimum:
            flag = "GAP"
        elif page == end and page > owner and fill < spill:
            flag = "SPILL"
        elif page == end and fill < minimum:
            flag = "SHORT"
        report.append((page, fill, topic, flag))
    return report


def typst_values(typst, root, main, label):
    command = [typst, "eval", f"query(<{label}>).map(m => m.value)", "--root", str(root), "--in", str(main)]
    result = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", check=False)
    if result.returncode != 0:  # Typst before 0.14 has no `eval`.
        command = [typst, "query", "--root", str(root), str(main), f"<{label}>", "--field", "value"]
        result = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", check=False)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip())
    return json.loads(result.stdout or "[]")


def measure(main, root, ppi):
    typst = shutil.which("typst")
    if not typst:
        raise RuntimeError("Typst is not installed. See https://typst.app/open-source/ to install it.")
    markers = typst_values(typst, root, main, "bw-topic")
    if not markers:
        raise RuntimeError("no topic markers found: is the book built on template.typ?")
    nofill = set(typst_values(typst, root, main, "bw-nofill"))
    geometry = markers[0]
    with tempfile.TemporaryDirectory() as folder:
        pattern = str(Path(folder) / "page-{0p}.png")
        result = subprocess.run([typst, "compile", "--root", str(root), str(main), pattern, "--ppi", str(ppi)],
                                capture_output=True, text=True, encoding="utf-8", check=False)
        if result.returncode != 0:
            raise RuntimeError(result.stderr.strip())
        fills = {}
        for number, path in enumerate(sorted(Path(folder).glob("page-*.png")), 1):
            _, height, rows = decode_png(path.read_bytes())
            scale = height / geometry["height"]
            fills[number] = page_fill(rows, round(geometry["top"] * scale), height - round(geometry["bottom"] * scale))
    return fills, markers, nofill


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check that every page of a Typst book is filled.")
    parser.add_argument("main", type=Path, help="the book's main .typ file")
    parser.add_argument("--root", type=Path, default=Path("."), help="Typst project root (default: current folder)")
    parser.add_argument("--min", type=float, default=0.8, help="lowest acceptable fill for a page (default 0.8)")
    parser.add_argument("--spill", type=float, default=0.25, help="a last page below this is a spill (default 0.25)")
    parser.add_argument("--budget", type=int, help="most pages the book may have")
    parser.add_argument("--ppi", type=int, default=24, help="render resolution (default 24)")
    parser.add_argument("--all", action="store_true", help="list every page, not only problems")
    args = parser.parse_args(argv)
    try:
        fills, markers, nofill = measure(args.main, args.root, args.ppi)
    except RuntimeError as error:
        print(f"page_fill: {error}", file=sys.stderr)
        return 2
    report = classify(fills, markers, nofill, args.min, args.spill)
    problems = [row for row in report if row[3] not in ("", "skip")]
    print(f"{'page':>4}  {'fill':>4}  {'flag':5}  topic")
    for page, fill, topic, flag in report:
        if args.all or flag not in ("", "skip"):
            print(f"{page:>4}  {fill:>4.2f}  {flag:5}  {topic}")
    for flag in sorted({row[3] for row in problems}):
        print(f"{flag}: {ADVICE[flag]}")
    over = args.budget is not None and len(fills) > args.budget
    budget = f" (budget {args.budget}{', OVER' if over else ''})" if args.budget else ""
    print(f"{len(fills)} pages{budget}, {len(problems)} to fix")
    return 1 if problems or over else 0


if __name__ == "__main__":
    sys.exit(main())
