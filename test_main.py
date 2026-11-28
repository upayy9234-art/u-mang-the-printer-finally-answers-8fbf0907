"""Tests for the printer comeback entry."""

import os
import tempfile
import unittest

import main


class EntryLineTests(unittest.TestCase):
    def test_line_passes_gate(self):
        line = main.validate(main.ENTRY_LINE)
        self.assertEqual(line, main.ENTRY_LINE)

    def test_line_length_within_cap(self):
        self.assertGreaterEqual(len(main.ENTRY_LINE), 1)
        self.assertLessEqual(len(main.ENTRY_LINE), 240)

    def test_line_is_single_line(self):
        self.assertNotIn("\n", main.ENTRY_LINE)
        self.assertNotIn("\r", main.ENTRY_LINE)

    def test_line_is_not_only_whitespace(self):
        self.assertTrue(main.ENTRY_LINE.strip())

    def test_line_is_utf8(self):
        main.ENTRY_LINE.encode("utf-8")

    def test_validate_rejects_multiline(self):
        with self.assertRaises(ValueError):
            main.validate("first line\nsecond line")

    def test_validate_rejects_blank(self):
        with self.assertRaises(ValueError):
            main.validate("   ")

    def test_validate_rejects_surrounding_whitespace(self):
        with self.assertRaises(ValueError):
            main.validate(" padded line")
        with self.assertRaises(ValueError):
            main.validate("padded line ")

    def test_validate_rejects_overlong(self):
        with self.assertRaises(ValueError):
            main.validate("x" * 241)


class OutputTests(unittest.TestCase):
    def test_main_writes_entry_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.environ["MAKEFUN_OUTPUT_DIR"] = tmp
            try:
                self.assertEqual(main.main(), 0)
                path = os.path.join(tmp, "entry.txt")
                with open(path, encoding="utf-8") as handle:
                    content = handle.read()
            finally:
                del os.environ["MAKEFUN_OUTPUT_DIR"]
        self.assertEqual(content, main.ENTRY_LINE + "\n")

    def test_output_is_deterministic(self):
        outputs = []
        for _ in range(2):
            with tempfile.TemporaryDirectory() as tmp:
                os.environ["MAKEFUN_OUTPUT_DIR"] = tmp
                try:
                    main.main()
                    with open(os.path.join(tmp, "entry.txt"), "rb") as handle:
                        outputs.append(handle.read())
                finally:
                    del os.environ["MAKEFUN_OUTPUT_DIR"]
        self.assertEqual(outputs[0], outputs[1])


if __name__ == "__main__":
    unittest.main()
