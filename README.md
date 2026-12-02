# censored

[Try the online encoder](https://inaltoasinistra.github.io/censored/) or run `censored` from the command line.
Both turn ordinary text into stylized Unicode that people can still read.
The encoder replaces letters with visually related Unicode symbols. It can also turn a group of letters into
a single character: for example, `av` in Italian `nave` can become `ꜹ`, and `oo` in English `moon`
can become `ꝏ`. The output is randomized, so the same word can look different each time:

- `ciao` → `¢!ꜵ` or `¢!ΔΘ`
- `caffè` → `¢Δﬀè` or `¢Λƒƒè`
- `playground` → `ƥℓꜼǥЯØ∪ИÐ` or `ƥℓΛ¥9ЯΘ∪ηÐ`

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

Edit `docs/rules.json`, shared by the CLI and the webpage. Each entry has a match weight and weighted replacements:

```json
{
  "ae": [7, [["æ", 3], ["Æ", 1]]],
  "a": [3, [["Λ", 3], ["Δ", 1]]]
}
```

When the next letters are `ae`, both rows match. Their outer weights give `ae` a 7-in-10 chance and `a` a
3-in-10 chance. If `ae` wins, its inner weights give `æ` a 3-in-4 chance and `Æ` a 1-in-4 chance.
Adding a replacement to a row changes only the choice of symbol, not how often the row wins.

## Web version

Run `./docs-scripts/serve.sh` and open <http://localhost:9000/>. Text is encoded entirely in the browser.
To publish, select **Deploy from a branch** in GitHub Settings → Pages, with branch `master` and folder `/docs`.
No build step is needed.

Run the Python tests with `python3 -m unittest` and the JavaScript tests with `node --test test_*.mjs`.
Both suites use the same test cases to check overlapping matches, symbol weights, and Unicode handling.
