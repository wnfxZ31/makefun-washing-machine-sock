#!/usr/bin/env python3
"""The washing machine confesses, in one line.

Revision pass: the gate below re-checks the 160-character cap and the
no-wrapping-quotes rule before anything is written, so a future edit to
the line cannot silently break the bounty's one-line contract.

The twist is payroll, not magic: the machine did not lose the sock,
it kept the grey gym sock on the spin cycle as overtime pay for
being overloaded every Sunday under the fiction of "one more shirt".
A specific sock, a specific cycle, a specific owner habit, and the
punchline lands in the back half.

Running this file checks the line against its rules (one line, no
wrapping quotes, at most 160 characters) and writes it to entry.txt
inside the output folder. MAKEFUN_OUTPUT_DIR moves that folder for
local runs; the default destination is /output.
"""

import os
import sys

CONFESSION = (
    "I ate the grey gym sock on the spin cycle because you overload me "
    "every Sunday and call it 'one more shirt' — consider it my overtime pay."
)
CHARACTER_BUDGET = 160


def rule_breaks(text):
    """Every way the confession breaks its rules; empty means clean."""
    breaks = []
    if not text.strip():
        breaks.append("the confession is empty")
    if "\n" in text or "\r" in text:
        breaks.append("the confession spans more than one line")
    if text != text.strip():
        breaks.append("the confession has padding at an edge")
    if text[:1] in "\"'" and text[-1:] == text[:1]:
        breaks.append("the confession is wrapped in quotes")
    if not text.startswith("I "):
        breaks.append("the machine must speak in first person")
    if len(text) > CHARACTER_BUDGET:
        breaks.append(f"{len(text)} characters exceeds {CHARACTER_BUDGET}")
    return breaks


def deliver(text):
    """Write the line plus one trailing newline; return the path."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(text + "\n")
    return path


def main():
    breaks = rule_breaks(CONFESSION)
    if breaks:
        for item in breaks:
            print(f"gate: {item}", file=sys.stderr)
        return 1
    written_to = deliver(CONFESSION)
    with open(written_to, encoding="utf-8") as stream:
        if stream.read() != CONFESSION + "\n":
            print("gate: written file does not match the confession", file=sys.stderr)
            return 1
    print(CONFESSION)
    print(f"[{len(CONFESSION)} of {CHARACTER_BUDGET} characters]")
    print(f"written to {written_to}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
