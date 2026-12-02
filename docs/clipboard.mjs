export async function copyOutput(text, clipboard) {
    try {
        await clipboard.writeText(text);
        return "Copied.";
    } catch {
        return "Select the encoded text and copy it manually.";
    }
}
