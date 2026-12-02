import json
import random
import re
import runpy
import subprocess
import unittest
from pathlib import Path

script = runpy.run_path(str(Path(__file__).with_name("censored")))
RULES = script["RULES"]
encode = script["encode"]


class TestEncoder(unittest.TestCase):
    def test_weighted_choices(self) -> None:
        cases = json.loads(Path(__file__).with_name("test_cases.json").read_text(encoding="utf-8"))
        for text, draws, expected in cases:
            with self.subTest(text=text, expected=expected):
                rng = random.Random()
                rng.random = iter(draws).__next__
                self.assertEqual(encode(text, rng), expected)
                self.assertRaises(StopIteration, rng.random)

    def test_preview_cli(self) -> None:
        command = Path(__file__).resolve().with_name("censored")
        preview = subprocess.check_output([command, "--test"], text=True)
        words = []
        starts = []
        for line in preview.splitlines():
            word, *variants = line.split()
            words.append(word)
            self.assertEqual(len(variants), 5)
            self.assertEqual(len(set(variants)), 5)
            positions = []
            for cell in re.finditer(r"\S+", line):
                prefix = line[:cell.start()]
                positions.append(len(prefix) + prefix.count("乙"))
            if not starts:
                starts = positions
            self.assertEqual(positions, starts)
            self.assertNotIn(word, variants)
        self.assertEqual(tuple(words), script["TEST_WORDS"])
        self.assertTrue(all(any(key in word for word in words) for key in RULES))

    def test_limited_variants(self) -> None:
        variants = script["preview_encodings"]("A")
        self.assertEqual(len(variants), 5)
        self.assertEqual(set(variants[:2]), {"Λ", "Δ"})
        self.assertEqual(script["preview_encodings"]("!"), ["!"] * 5)

    def test_group_variants(self) -> None:
        for group, variants in {"av": "ꜹꜻꜸꜺ", "au": "ꜷꜶ", "ao": "ꜵꜴ", "ay": "ꜽꜼ", "oo": "ꝏꝎ", "st": "ﬆ"}.items():
            with self.subTest(group=group):
                self.assertEqual(set(dict(RULES[group][1])), set(variants))

    def test_english_and_italian_groups(self) -> None:
        groups = ("st", "ff", "ffi", "fi", "fl", "ffl", "ue", "oo", "av", "au", "ao", "ay")
        for group, symbol in zip(groups, "ﬆﬀﬃﬁﬂﬄᵫꝏꜹꜷꜵꜽ", strict=True):
            with self.subTest(group=group):
                outputs = {encode(group, random.Random(seed)) for seed in range(100)}
                self.assertIn(symbol, outputs)
                self.assertTrue(any(len(output) > 1 for output in outputs))

    def test_group_and_separate_letters(self) -> None:
        outputs = {encode("ae", random.Random(seed)) for seed in range(100)}
        self.assertIn("æ", outputs)
        self.assertIn("Æ", outputs)
        self.assertTrue(any(len(output) == 2 for output in outputs))

    def test_uppercase_and_unmapped_text(self) -> None:
        self.assertEqual(encode("AE! ☃", random.Random(12)), encode("ae", random.Random(12)) + "! ☃")

    def test_alphabet(self) -> None:
        for letter in "abcdefghijklmnopqrstuvwxyz":
            _, options = RULES[letter]
            self.assertTrue(options)
            for symbol, weight in options:
                self.assertNotEqual(letter.casefold(), symbol.casefold())
                self.assertGreater(weight, 0)
