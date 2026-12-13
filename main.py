#!/usr/bin/env python3
"""Entry for the funniest-excuse-for-being-late bounty.

The winning angle is escalation in miniature: a mundane delay,
a pet promoted to property owner, and a narrator who treats
that promotion as legally binding. Everything before the final
clause sounds almost reasonable, which is why the last words
carry the whole joke.
"""

# Kept as two fragments so the setup and the punchline can be
# tuned independently without touching the printing logic.
SETUP = "Sorry I'm late, my cat was asleep on my keys "
PUNCHLINE = "and I don't negotiate with landlords."


def assemble() -> str:
    """Join the fragments into the single output line."""
    return SETUP + PUNCHLINE


def enforce_single_line(candidate: str) -> str:
    """Reject anything that would break the one-line rule.

    A stray newline, carriage return, or padding at either end
    raises immediately, so a careless future edit fails here
    instead of quietly shipping a malformed entry.
    """
    if candidate.strip() != candidate or not candidate:
        raise ValueError("output needs real text and no outer padding")
    if any(mark in candidate for mark in ("\n", "\r")):
        raise ValueError("output must stay on a single line")
    return candidate


def main() -> None:
    print(enforce_single_line(assemble()))


if __name__ == "__main__":
    main()
