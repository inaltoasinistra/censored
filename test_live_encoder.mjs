import assert from "node:assert/strict";
import test from "node:test";
import {bindLiveEncoder} from "./docs/live-encoder.mjs";

test("initial text, edits and clearing keep the output and controls in sync", () => {
    const form = new EventTarget();
    const input = Object.assign(new EventTarget(), {value: "A"});
    const output = {}, copy = {}, reroll = {}, status = {};
    bindLiveEncoder(form, input, output, copy, reroll, status, {a: [1, [["Λ", 1]]]});
    assert.equal(output.value, "Λ");
    status.textContent = "Copied.";
    input.value = "Aa!";
    input.dispatchEvent(new Event("input"));
    assert.equal(output.value, "ΛΛ!");
    assert.equal(status.textContent, "");
    assert.equal(copy.disabled, false);
    assert.equal(reroll.disabled, false);
    input.value = "";
    input.dispatchEvent(new Event("input"));
    assert.equal(output.value, "");
    assert.equal(copy.disabled, true);
    assert.equal(reroll.disabled, true);
});
