#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty.

Deterministic, no network, no dependencies. Writes to
$MAKEFUN_OUTPUT/entry.txt when set, otherwise /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    "In 2027, an autonomous AI will find a DeFi bug every human auditor "
    "missed, drain $100M+ in one transaction, and force the top 20 "
    "protocols to pay rival AI red-teams in onchain bounties."
)


def main() -> None:
    if not (1 <= len(ENTRY) <= 200) or not ENTRY.strip():
        raise ValueError("entry must be 1-200 characters and not only whitespace")
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise ValueError("entry must be one trimmed line, exactly as judged")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
