"""One Line: Your Wi-Fi Router Finally Confesses.

Writes a single-line confession from the router explaining why it
dies at the worst moment every night, to entry.txt.
"""

LINE = (
    "You update me at 3 a.m. and restart me with a toothpick, "
    "so I die at the finale. Fair is fair."
)


def validate(line):
    """Enforce the gate: UTF-8, 1-280 characters, exactly one line."""
    if not isinstance(line, str):
        raise TypeError("entry must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 280:
        raise ValueError("entry must be 1-280 characters")
    line.encode("utf-8")
    return line


def main():
    """Write the validated confession to entry.txt and echo it."""
    import os

    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
