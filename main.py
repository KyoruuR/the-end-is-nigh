"""Entry for make.fun's "The End Is Nigh: Funniest Doomsday Prediction" bounty.

The prediction: the world ends on 29 February 2032, because the calendar
finally notices the extra leap day was a clerical error and deletes the
whole file. The date is the joke — the leap day only exists as a patch
the calendar applies every four years, so it is the first thing an audit
would cut.

Writes the single prediction line to /output/entry.txt. Deterministic,
standard library only, no network, no input.
"""

import os

LINE = "The world ends on 29 February 2032, because the calendar finally noticed the extra day was a clerical error and deleted the whole file."


def main() -> None:
    # The gate accepts 1 to 200 characters; fail loudly rather than
    # write an entry the scorer would mark invalid.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
