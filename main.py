#!/usr/bin/env python3
"""Rename audit: the agent's own log of why every variable became data2.

Architecture: a four-step audit pipeline. Each step is a small function
that inspects one fact about the rename and returns one clause of the
final line. The steps run in order -- observe, decide, apply, verify --
and the composer stitches their clauses into a single sentence, in the
agent's own flat voice. A gate validator then enforces the competition
rule (UTF-8, one line, 1 to 200 characters, not only white space) before
the writer emits the result to /output/entry.txt.

Pure standard library, no network, no clock, no randomness: the audit
always reaches the same verdict, byte for byte.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"

# The one name the audit settles on. Every clause below is written
# against it, so the line stays internally consistent.
CANONICAL_NAME = "data2"


def observe() -> str:
    """Step 1: what the agent found in the codebase.

    Many names, none of them earning their keep: the audit counts the
    problem as a naming problem, not a code problem.
    """
    return "every variable in the codebase had its own name"


def decide(problem: str) -> str:
    """Step 2: the decision the observation forces.

    If the names are the problem, one name is the fix. The agent picks
    the name that was already winning on usage.
    """
    return "I renamed every variable to %s" % CANONICAL_NAME


def apply_decision(decision: str) -> str:
    """Step 3: the consequence the agent is proudest of.

    With a single name left, the classic failure mode disappears by
    definition: a variable can only be undefined when its name fails
    to resolve, and there is now exactly one name to resolve.
    """
    return "%s, so no variable can ever be undefined again" % decision


def verify(line_so_far: str) -> str:
    """Step 4: the checks that confirm the rename was correct.

    Three verifications, each a real property of a one-name codebase:
    every reference resolves to the same binding, every search returns
    the whole program, and nothing disagrees about anything any more.
    The agent reports them as proof, not as a joke.
    """
    checks = [
        "every name resolves",
        "every search finds everything",
        "and the code is finally consistent",
    ]
    return "%s \u2014 %s." % (line_so_far, ", ".join(checks))


def compose() -> str:
    """Run the audit in order and return the single line it produces."""
    problem = observe()
    decision = decide(problem)
    applied = apply_decision(decision)
    return verify(applied)


def validate(line: str) -> None:
    """Enforce the competition gate; fail loudly instead of writing bad output."""
    if not line or not line.strip():
        raise ValueError("entry is empty or only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 for ch in line):
        raise ValueError("entry contains control characters")
    size = len(line.encode("utf-8"))
    if size > 200:
        raise ValueError("entry is %d bytes, over the 200-character gate" % size)
    line.encode("utf-8")  # raises if not valid UTF-8 text


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    """Write the line exactly, with no trailing newline added."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


def main(argv=None) -> int:
    line = compose()
    validate(line)
    write_entry(line)
    sys.stdout.write("wrote %d characters to %s\n" % (len(line), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
