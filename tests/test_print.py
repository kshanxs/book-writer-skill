#!/usr/bin/env python3
"""Tests the print templates, the page-fill check and PDF export. Uses only the standard library."""

import importlib.util
import json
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
TEMPLATE = REPO / "book-writer" / "assets" / "study-notes" / "Book"
BANK = REPO / "book-writer" / "assets" / "book-memory-bank"
CHECKER = BANK / "Production" / "Scripts" / "page_fill.py"
TRADE = BANK / "Production" / "Print" / "trade.typ"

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

    def test_trade_allows_short_chapter_ends_and_recto_blanks(self):
        trade = [dict(marker(3, "One"), profile="trade"), dict(marker(7, "Two"), profile="trade")]
        flags = self.flags({1: 0.4, 2: 1.0, 3: 0.97, 4: 0.99, 5: 0.5, 6: 0.0, 7: 0.97, 8: 0.3}, trade, [1, 2])
        self.assertEqual(flags, {1: "skip", 2: "skip", 3: "", 4: "", 5: "", 6: "skip", 7: "", 8: ""})

    def test_trade_still_flags_spills_and_gaps(self):
        trade = [dict(marker(1, "One"), profile="trade"), dict(marker(4, "Two"), profile="trade")]
        flags = self.flags({1: 0.6, 2: 0.95, 3: 0.05, 4: 0.9}, trade)
        self.assertEqual(flags, {1: "GAP", 2: "", 3: "SPILL", 4: ""})

    def test_notes_flag_a_blank_page_before_a_topic(self):
        flags = self.flags({1: 0.9, 2: 0.0, 3: 0.9}, [marker(1, "A"), marker(3, "B")])
        self.assertEqual(flags[2], "BLANK")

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
        return subprocess.run([sys.executable, str(CHECKER), main, "--all", *args],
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


@unittest.skipUnless(shutil.which("typst"), "typst not found")
class TradeTemplateTests(unittest.TestCase):
    def test_novel_layout_passes_the_check(self):
        root = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, root, ignore_errors=True)
        shutil.copy(TRADE, root / "trade.typ")
        chapters = "".join(f"= Chapter {n}\n" + "#lorem(90)\n\n" * (n * 4) + "#divider()\n#lorem(60)\n" for n in (1, 2, 3))
        (root / "main.typ").write_text('#import "trade.typ": *\n#show: book.with(title: "T", author: "A", '
                                       'dedication: [For M.], chapter-start: "recto", contents: true)\n' + chapters,
                                       encoding="utf-8")
        result = subprocess.run([sys.executable, str(CHECKER), "main.typ", "--all"], cwd=str(root), text=True,
                                encoding="utf-8", capture_output=True, check=False)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        starts = subprocess.run(["typst", "eval", "query(<bw-topic>).map(m => m.value.page)", "--in", "main.typ"],
                                cwd=str(root), text=True, encoding="utf-8", capture_output=True, check=False)
        if starts.returncode == 0:
            self.assertTrue(all(page % 2 == 1 for page in json.loads(starts.stdout)), starts.stdout)


@unittest.skipUnless(shutil.which("typst") and shutil.which("pandoc"), "typst or pandoc not found")
class ExportPdfTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.root, ignore_errors=True)
        (self.root / "Chapters").mkdir()
        shutil.copytree(BANK, self.root / "book-memory-bank")
        self.script = self.root / "book-memory-bank" / "Production" / "Scripts" / "book.py"
        for n in (1, 2):
            text = f"# Chapter {n}\n\n" + "The tide came in over the flats. " * 120 + "\n\n---\n\nAfter the *break*.\n"
            (self.root / "Chapters" / f"Chapter0{n}.md").write_text(text, encoding="utf-8")

    def export(self, *args):
        return subprocess.run([sys.executable, str(self.script), "export", "pdf", *args], cwd=str(self.root),
                              text=True, encoding="utf-8", capture_output=True, check=False)

    def test_builds_a_pdf_and_cleans_up(self):
        result = self.export("--trim", "6x9", "--recto")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertTrue((self.root / "Manuscript" / "BOOK.pdf").read_bytes().startswith(b"%PDF"))
        self.assertIn("Layout:", result.stdout)
        leftovers = [p.name for p in self.root.iterdir() if p.name.startswith(".print-")]
        self.assertEqual(leftovers, [])
        self.assertEqual(list(self.root.rglob("__pycache__")), [])

    def test_bad_trim_keeps_previous_pdf(self):
        manuscript = self.root / "Manuscript"
        manuscript.mkdir()
        (manuscript / "BOOK.pdf").write_text("PREVIOUS", encoding="utf-8")
        result = self.export("--trim", "six by nine")
        self.assertEqual(result.returncode, 1)
        self.assertIn("Trim size", result.stderr)
        self.assertEqual((manuscript / "BOOK.pdf").read_text(encoding="utf-8"), "PREVIOUS")

    def test_research_flags_block_final_but_not_draft(self):
        (self.root / "Chapters" / "Chapter03.md").write_text("# Three\n\nA date [NEED RESEARCH: year].\n", encoding="utf-8")
        self.assertEqual(self.export().returncode, 1)
        self.assertEqual(self.export("--draft").returncode, 0)
        self.assertTrue((self.root / "Manuscript" / "BOOK_DRAFT.pdf").is_file())


class MissingTypstTests(unittest.TestCase):
    def test_missing_typst_is_friendly(self):
        result = subprocess.run([sys.executable, str(CHECKER), "main.typ"], text=True, encoding="utf-8",
                                capture_output=True, env=dict(os.environ, PATH=""), check=False)
        self.assertEqual(result.returncode, 2)
        self.assertIn("Typst is not installed", result.stderr)


if __name__ == "__main__":
    unittest.main()
