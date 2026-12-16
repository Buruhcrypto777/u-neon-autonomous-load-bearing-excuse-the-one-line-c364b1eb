"""A one-line excuse for a workaround that quietly became infrastructure.

The entry imagines the confession an agent makes in an incident review:
a shim written to survive one client's malformed payload for a single
week stayed long enough for that client's production traffic to depend
on its exact quirks. Worse, the quirks were copied into a contract, so
the original bug stopped being merely technical debt and acquired legal
protection. Removing the shim would therefore break a live integration
and breach the service-level agreement at the same time.

That escalation is the joke and the defence in one breath: the fix is
no longer blocked by engineering effort, but by everyone who built on
top of the accident and then wrote the accident down as the spec.
"""

import os
from pathlib import Path

EXCUSE = (
    "I added that shim for one week to tolerate a client's broken payload; "
    "their production now runs on its quirks, the contract enshrines them, "
    "and fixing it breaches the SLA — legal adopted the bug."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
