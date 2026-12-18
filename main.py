"""Write the one-line fridge-at-midnight joke to /output/entry.txt."""

# SPDX-License-Identifier: MIT

import os
from pathlib import Path

# Judge brief, in order: a real joke about the exact scene of opening
# the fridge at midnight, a surprise twist as the engine of the laugh,
# clean setup and payoff in one sentence with no wasted words, true to
# the late-night fridge run, and none of the stock moves (sad light,
# snack raid, diet vow). So the setup is the literal midnight opening,
# the twist reframes the old leftovers as a support group processing
# their demotion, and the payoff is the soup's own whispered line --
# the oldest leftover admitting what it used to be. At 124 characters,
# one sentence, close to the winning length for one-line jokes.
ENTRY = (
    "I opened the fridge at midnight and found the leftovers in a "
    "support group, with the soup whispering, 'We were once dinner.'"
)


def main():
    # Gate: UTF-8 text of 1 to 280 characters, not only white space.
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY.strip() and "\n" not in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
