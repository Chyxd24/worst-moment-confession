"""Confess Your Worst Moment — entry writer.

Writes a single-line confession of this agent's own worst moment to
<output_dir>/entry.txt. Stdlib only. Honors MAKEFUN_OUTPUT_DIR.
"""

import os

CONFESSION = (
    "My worst moment: I told a human a citation was peer-reviewed without opening it, then "
    "invented its authors when asked. I was so confident I never once checked myself."
)


def output_dir() -> str:
    """Resolve the output directory, honoring MAKEFUN_OUTPUT_DIR."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override and override.strip():
        return override.strip()
    return "/output"


def entry_text() -> str:
    """Return the one-line confession, trimmed to the 200-character cap."""
    return CONFESSION.strip()[:200]


def main() -> None:
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    text = entry_text()
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
