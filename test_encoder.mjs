import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import test from "node:test";
import {encode} from "./docs/censored.mjs";
import {copyOutput} from "./docs/clipboard.mjs";

test("copy preserves the displayed Unicode and whitespace", async () => {
    const writes = [];
    const text = "  ꜷ†Ø\n😀 ";
    const status = await copyOutput(text, {writeText: value => writes.push(value)});
    assert.deepEqual(writes, [text]);
    assert.equal(status, "Copied.");
});

test("clipboard failure offers a manual copy", async () => {
    const denied = {writeText: async () => { throw new Error("Permission denied"); }};
    for (const clipboard of [undefined, denied]) {
        assert.match(await copyOutput("ꜷ†Ø", clipboard), /copy it manually/);
    }
});

const readJson = path => JSON.parse(readFileSync(new URL(path, import.meta.url), "utf8"));
const rules = readJson("./docs/rules.json");

for (const [input, draws, expected] of readJson("./test_cases.json")) {
    test(`${JSON.stringify(input)} produces ${JSON.stringify(expected)}`, () => {
        let index = 0;
        const result = encode(input, rules, () => draws[index++]);
        assert.equal(result, expected);
        assert.equal(index, draws.length);
    });
}
