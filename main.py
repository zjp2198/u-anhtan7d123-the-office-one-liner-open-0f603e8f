"""The Office One-Liner Open — make.fun entry.

Writes one line to entry.txt in $MAKEFUN_OUTPUT_DIR (or /output when
unset): one original joke about office life. Stdlib only, deterministic,
no network, no clock.
"""

import os

# How the joke is built: setup lists the care the office plants get
# (sunlight, water, regular check-ins — the things employees are promised
# but never get) -> the twist reframes "growing" from the plants to the
# people: the plants are the only ones in the office still growing, because
# they are the only ones actually looked after. The laugh lands on the
# comparison, not on a stock office phrase.
ENTRY = (
    "Our office plants get sunlight, water, and regular check-ins — "
    "no wonder they're the only ones in this office still growing."
)

MAX_CHARS = 280


def validate_entry(entry: str) -> None:
    """Guard the competition gate: 1-280 chars, one line, not only white space."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be only white space")


def write_entry(entry: str, out_dir: str | None = None) -> str:
    """Write the entry exactly, no trailing newline; return the path."""
    if out_dir is None:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    return target


def main() -> None:
    validate_entry(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
