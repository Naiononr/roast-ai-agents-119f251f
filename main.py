#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — make.fun entry.

Writes a single one-line roast of overhyped AI agents to
/output/entry.txt. Deterministic, offline, no secrets, no network:
the whole entry is this file plus the line it carries.
"""

import os

ROAST = "Every agent demo ends the same way: the human quietly takes the keyboard back and calls it 'supervision'."


def main() -> None:
    # Self-check the same gate the sealed scorer applies: UTF-8 text of
    # 1 to 160 characters, one sentence, not only white space.
    assert 1 <= len(ROAST) <= 160, f"roast is {len(ROAST)} chars"
    assert "\n" not in ROAST and ROAST.strip(), "roast must be one non-blank line"
    assert ROAST.endswith(".") and ". " not in ROAST, "roast must be a single sentence"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")
    print(ROAST)


if __name__ == "__main__":
    main()
