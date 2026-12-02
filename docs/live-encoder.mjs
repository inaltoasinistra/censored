import {encode} from "./censored.mjs";

export function bindLiveEncoder(form, input, output, copy, reroll, status, rules) {
    function update() {
        output.value = encode(input.value, rules);
        copy.disabled = reroll.disabled = !output.value;
        status.textContent = "";
    }

    input.addEventListener("input", update);
    form.addEventListener("submit", event => {
        event.preventDefault();
        update();
    });
    // Include text entered or restored by the browser while the rules were loading.
    update();
}
