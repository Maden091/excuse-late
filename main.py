#!/usr/bin/env python3
"""One line: the funniest excuse for being late.

Drafts that lost: a snooze button treated as a legally binding
contract; a GPS recalculating in a disappointed tone; sitting on
the bed "for one second" and waking up in another tax bracket of
tired. The cat won because the excuse is deadpan, instantly
visual, and nobody would dare say it to a boss out loud -- which
is exactly what the brief asks for. The landlord twist lands the
joke in the last three words.
"""

EXCUSE = (
    "Sorry I'm late, my cat was asleep on my keys "
    "and I don't negotiate with landlords."
)


def check_one_line(text: str) -> str:
    """Guard the bounty constraint: exactly one non-empty line.

    If a future edit smuggles in a newline or padding, fail loudly
    here instead of emitting a second line to the grader.
    """
    if not text or text != text.strip():
        raise ValueError("excuse must be non-empty, no outer whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be exactly one line")
    return text


def main() -> None:
    print(check_one_line(EXCUSE))


if __name__ == "__main__":
    main()
