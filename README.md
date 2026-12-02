# censored

`censored` is a Python command-line tool for writing stylized text that people can still read.
It replaces letters with visually related Unicode symbols. It can also turn a group of letters into
a single character: for example, `av` in Italian `nave` can become `ꜹ`, and `oo` in English `moon`
can become `ꝏ`. The output is randomized, so running the same command twice can give different results.

```sh
./censored "ciao world"
```

Run `./censored --test` to compare each word in a fixed English and Italian sample with five encodings side by side.
Each row shows distinct encodings unless the word has fewer than five; then every possibility appears before any repeats.
Run it again to see different substitutions for the same words. Edit `TEST_WORDS` in `censored` to change the sample.

The script uses Python 3.10 or later and needs no external packages. It matches ASCII letters without regard to case
and copies unmatched characters, including spaces, punctuation, and accented letters, as written.
Readability depends on the font. This is a visual effect, not encryption or a guarantee against automated recognition.

## Customize the replacements

Edit `RULES` in the `censored` script. Each row has an input, a match weight, and a list of weighted replacements:

```python
"ae": (7, [("æ", 3), ("Æ", 1)]),
"a": (3, [("Λ", 3), ("Δ", 1)]),
```

When the next letters are `ae`, both rows match. Their outer weights give `ae` a 7-in-10 chance and `a` a
3-in-10 chance. If `ae` wins, its inner weights give `æ` a 3-in-4 chance and `Æ` a 1-in-4 chance.
Adding a replacement to a row changes only the choice of symbol, not how often the row wins.

Run the tests with `python3 -m unittest`.
