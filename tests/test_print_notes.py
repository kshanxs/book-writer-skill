#!/usr/bin/env python3
"""Tests the print notes template and its page-fill check. Uses only the standard library."""

import importlib.util
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
TEMPLATE = REPO / "book-writer" / "assets" / "print-notes" / "Book"
CHECKER = TEMPLATE / "page_fill.py"

sys.dont_write_bytecode = True  # keep the template folder free of caches
spec = importlib.util.spec_from_file_location("page_fill", CHECKER)
page_fill = importlib.util.module_from_spec(spec)
spec.loader.exec_module(page_fill)


def encode_png(pixels, color=6):
    """Encode rows of RGBA tuples, cycling through all five PNG filters."""
    channels = {0: 1, 2: 3, 6: 4}[color]
    raw, previous = bytearray(), bytes(len(pixels[0]) * channels)
    for y, row in enumerate(pixels):
        line = bytes(value for pixel in row for value in pixel[:channels])
        kind = y % 5
        out = bytearray()
        for i, value in enumerate(line):
            left = line[i - channels] if i >= channels else 0
            up = previous[i]
            corner = previous[i - channels] if i >= channels else 0
            if kind == 0:
                guess = 0
            elif kind == 1:
                guess = left
            elif kind == 2:
                guess = up
            elif kind == 3:
                guess = (left + up) >> 1
            else:
                p = left + up - corner
                pa, pb, pc = abs(p - left), abs(p - up), abs(p - corner)
                guess = left if pa <= pb and pa <= pc else up if pb <= pc else corner
            out.append((value - guess) & 255)
        raw += bytes([kind]) + out
        previous = line

    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))

    header = struct.pack(">IIBBBBB", len(pixels[0]), len(pixels), 8, color, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header) + chunk(b"IDAT", zlib.compress(bytes(raw))) + chunk(b"IEND", b"")


def page_image(width, height, dark_rows):
    white, black = (255, 255, 255, 255), (0, 0, 0, 255)
    return [[black if y in dark_rows else white for _ in range(width)] for y in range(height)]


class DecodeTests(unittest.TestCase):
    def test_all_filters_round_trip(self):
        pixels = [[((x * 37 + y * 11) % 256, (x * 5) % 256, (y * 13) % 256, 255) for x in range(9)] for y in range(10)]
        width, height, rows = page_fill.decode_png(encode_png(pixels))
        self.assertEqual((width, height), (9, 10))
        for y in range(10):
            expected = [(299 * r + 587 * g + 114 * b) // 1000 for r, g, b, _ in pixels[y]]
            self.assertEqual(rows[y], expected)

    def test_transparent_pixels_count_as_white(self):
        _, _, rows = page_fill.decode_png(encode_png([[(0, 0, 0, 0)] * 4]))
        self.assertEqual(rows[0], [255] * 4)

    def test_rgb_and_grey_images(self):
        for color in (0, 2):
            _, _, rows = page_fill.decode_png(encode_png([[(10, 10, 10, 255), (250, 250, 250, 255)]], color))
            self.assertEqual(rows[0], [10, 250])

    def test_rejects_other_files(self):
        with self.assertRaises(ValueError):
            page_fill.decode_png(b"GIF89a")


class FillTests(unittest.TestCase):
    def test_fill_measures_text_area_only(self):
        # Header in row 1 and footer in row 18 sit in the margins and are ignored.
        rows = page_fill.decode_png(encode_png(page_image(20, 20, {1, 4, 9, 18})))[2]
        self.assertEqual(page_fill.page_fill(rows, top=2, bottom=17), round(8 / 15, 2))

    def test_empty_page_is_zero(self):
        rows = page_fill.decode_png(encode_png(page_image(20, 20, {1, 18})))[2]
        self.assertEqual(page_fill.page_fill(rows, top=2, bottom=17), 0.0)


def marker(page, title):
    return {"page": page, "title": title, "level": 2}


class ClassifyTests(unittest.TestCase):
    def flags(self, fills, markers, nofill=()):
        return {page: flag for page, _, _, flag in page_fill.classify(fills, markers, set(nofill))}

    def test_full_book_passes(self):
        fills = {1: 1.0, 2: 0.95, 3: 1.0, 4: 0.88}
        self.assertEqual(set(self.flags(fills, [marker(2, "A"), marker(3, "B")], [1]).values()), {"", "skip"})

    def test_spill_short_gap_and_blank(self):
        fills = {1: 0.9, 2: 0.1, 3: 0.5, 4: 0.6, 5: 0.9, 6: 0.0, 7: 0.9}
        markers = [marker(1, "Spills"), marker(3, "Short"), marker(4, "Gap"), marker(6, "Blank")]
        self.assertEqual(self.flags(fills, markers),
                         {1: "", 2: "SPILL", 3: "SHORT", 4: "GAP", 5: "", 6: "BLANK", 7: ""})

    def test_unit_and_first_topic_share_a_page(self):
        report = page_fill.classify({1: 0.9}, [marker(1, "Unit I"), marker(1, "1. Topic")], set())
        self.assertEqual(report[0][2], "Unit I / 1. Topic")

    def test_front_matter_and_marked_pages_are_skipped(self):
        flags = self.flags({1: 0.1, 2: 0.2, 3: 0.3}, [marker(2, "A")], [3])
        self.assertEqual(flags, {1: "skip", 2: "GAP", 3: "skip"})


@unittest.skipUnless(shutil.which("typst"), "typst not found")
class TemplateTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.root, ignore_errors=True)
        shutil.copytree(TEMPLATE, self.root / "Book")

    def check(self, main, *args):
        return subprocess.run([sys.executable, str(self.root / "Book" / "page_fill.py"), main, "--all", *args],
                              cwd=str(self.root), text=True, encoding="utf-8", capture_output=True, check=False)

    def test_sample_builds_and_links_resolve(self):
        pdf = self.root / "sample.pdf"
        result = subprocess.run(["typst", "compile", "--root", ".", "Book/main.typ", str(pdf)], cwd=str(self.root),
                                text=True, encoding="utf-8", capture_output=True, check=False)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(pdf.is_file())
        values = subprocess.run(["typst", "eval", "query(<pyq-index>).len() + query(<pyq-1>).len() + query(<pyq-2>).len()",
                                 "--root", ".", "--in", "Book/main.typ"], cwd=str(self.root), text=True,
                                encoding="utf-8", capture_output=True, check=False)
        if values.returncode == 0:
            self.assertEqual(values.stdout.strip(), "3")

    def test_sample_is_reported_as_short(self):
        result = self.check("Book/main.typ")
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("SHORT", result.stdout)
        self.assertIn("2. Transpiration", result.stdout)
        self.assertNotIn("SPILL", result.stdout)

    def test_finds_each_kind_of_problem(self):
        (self.root / "Book" / "test.typ").write_text(
            '#import "template.typ": *\n#show: book.with(title: "T")\n'
            "= Unit\n== Full\n#block(width: 100%, height: 1fr, fill: black)\n"
            "== Spills\n#block(width: 100%, height: 760pt, fill: black)\n"
            "== Blank\nText.\n#pagebreak()\n#pagebreak()\nMore text.\n", encoding="utf-8")
        result = self.check("Book/test.typ", "--budget", "4")
        self.assertEqual(result.returncode, 1, result.stderr)
        flags = {int(line[:4]): line[12:17].strip() for line in result.stdout.splitlines() if line[:4].strip().isdigit()}
        self.assertEqual(flags, {1: "", 2: "", 3: "SPILL", 4: "GAP", 5: "BLANK", 6: "SPILL"})
        self.assertIn("6 pages (budget 4, OVER)", result.stdout)

    def test_every_part_compiles(self):
        (self.root / "Book" / "parts.typ").write_text(
            '#import "template.typ": *\n#show: book.with(title: "T", header: [Course], footer: [Notes])\n'
            '#cover(title: [T], subtitle: [S], top-line: [Top], bottom-line: [Bottom])\n#contents()\n'
            '= Unit\n== Topic\n#q("7", "Paper")[Question?] <q-1>\n#ans\nAnswer #pg(<q-1>) #pg(<missing>).\n'
            '#fig("figures/water_cycle.svg", [Caption.], width: 50%)\n'
            '#beside([Text beside.], "figures/water_cycle.svg", [Caption.])\n'
            '#cards("Left", [One.], "Right", [Two.])\n#tip[Tip.]\n#trick[Trick.]\n#one[Q?][A.]\n', encoding="utf-8")
        result = subprocess.run(["typst", "compile", "--root", ".", "Book/parts.typ", str(self.root / "parts.pdf")],
                                cwd=str(self.root), text=True, encoding="utf-8", capture_output=True, check=False)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn("error", result.stderr)

    def test_nofill_page_is_skipped(self):
        (self.root / "Book" / "test.typ").write_text(
            '#import "template.typ": *\n#show: book.with(title: "T")\n= Unit\n== Short on purpose\n#nofill()\nOne line.\n',
            encoding="utf-8")
        result = self.check("Book/test.typ")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


class MissingTypstTests(unittest.TestCase):
    def test_missing_typst_is_friendly(self):
        result = subprocess.run([sys.executable, str(CHECKER), "main.typ"], text=True, encoding="utf-8",
                                capture_output=True, env=dict(os.environ, PATH=""), check=False)
        self.assertEqual(result.returncode, 2)
        self.assertIn("Typst is not installed", result.stderr)


if __name__ == "__main__":
    unittest.main()
