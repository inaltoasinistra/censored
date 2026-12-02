import random
import runpy
import unittest
from pathlib import Path

script = runpy.run_path(str(Path(__file__).with_name("censored")))
RULES = script["RULES"]
encode = script["encode"]


class TestEncoder(unittest.TestCase):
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
