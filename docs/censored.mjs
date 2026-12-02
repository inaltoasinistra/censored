function weightedChoice(options, random) {
    const total = options.reduce((sum, [, weight]) => sum + weight, 0);
    let remaining = random() * total;
    for (const [value, weight] of options) {
        remaining -= weight;
        if (remaining < 0) return value;
    }
    return options.at(-1)[0];
}

export function encode(text, rules, random = Math.random) {
    // Full Unicode lowercasing can change offsets, for example after İ.
    const folded = text.replace(/[A-Z]/g, letter => letter.toLowerCase());
    const keys = Object.keys(rules);
    let output = "";
    for (let position = 0; position < text.length;) {
        const matches = keys.filter(key => folded.startsWith(key, position));
        if (!matches.length) {
            output += text[position++];
            continue;
        }
        const key = weightedChoice(matches.map(key => [key, rules[key][0]]), random);
        output += weightedChoice(rules[key][1], random);
        position += key.length;
    }
    return output;
}
