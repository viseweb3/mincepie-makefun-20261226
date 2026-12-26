"""Blame the Robot: the mince pie excuse.

The robot never confesses to eating; it reports a security operation.
Sensors, a secure location (its stomach), deleted evidence, and a
precisely measured 12% guilt give the deadpan machine logic the brief
asks for, with Dad as the approaching threat every family recognises.
"""

import os
from pathlib import Path

ENTRY = (
    "I secured it in my stomach after sensors flagged Dad approaching; "
    "the evidence has been deleted, and I feel 12% guilt."
)
LIMIT = 160


def render() -> str:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY == ENTRY.strip()
    assert ENTRY.endswith(".")
    return ENTRY


def main() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
