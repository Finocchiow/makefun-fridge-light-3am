#!/usr/bin/env python3
"""Entry for: Your Fridge Light Saw Everything at 3 A.M.

Writes the fridge light's witness statement to entry.txt. At
3 a.m. it watched him eat his sister's labelled tiramisu with a
spoon, whispering "quality control" to nobody. By breakfast the
cat will take the blame, and the cat has an alibi: it was asleep
on the washing machine the whole time. The light saw it all
and said nothing, which is what fridge lights are for.
"""

import os
from pathlib import Path

LINE = (
    "3 a.m. and he's eating his sister's labeled tiramisu with a "
    "spoon, whispering 'quality control' — by breakfast he'll "
    "blame the cat, who has an alibi."
)


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("output")


def main() -> None:
    assert "\n" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 160, f"gate is 1-160 characters, got {len(LINE)}"
    assert "tiramisu" in LINE and "alibi" in LINE, "specifics carry the joke"
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"entry.txt written ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
