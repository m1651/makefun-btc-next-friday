"""Write a one-line Bitcoin price call for next Friday.

The call pairs one exact USD figure with the single positioning
reason behind it, so a reader can check the number afterwards.
"""

import os

# The entry text: one exact price, one concrete reason, one line.
CALL = (
    "Bitcoin closes Friday, Dec 18 at $49,240: nine straight red "
    "weeks leave shorts crowded, so modest spot buying forces "
    "covering into thin liquidity."
)

MAX_CHARS = 160


def validate(text):
    """Check the gate rules: single line, 1 to 160 characters."""
    if not text.strip():
        raise ValueError("entry text is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry text is {len(text)} chars, over {MAX_CHARS}")
    return text


def write_entry(text):
    """Write the call to /output/entry.txt, with a local fallback."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
    os.chmod(path, 0o644)
    return path


def main():
    text = validate(CALL)
    path = write_entry(text)
    print(f"wrote {len(text)} chars to {path}: {text}")


if __name__ == "__main__":
    main()
