#!/usr/bin/env python3
"""Santa's Late Delivery Excuse — one-line entry generator.

Joke structure
--------------
The entry opens with a flat denial ("I wasn't late"), which reframes the
accusation before any excuse is offered: Santa is not apologising, he is
correcting the record. The precise timestamp "3:12" then grounds the scene
in a specific, checkable-feeling moment rather than a vague Christmas Eve,
and the detail of the dad eating the cookies in his boxers supplies the
visual gag — the household's secret Santa caught mid-shift, out of costume.

The middle turns on a quiet pact between the real Santa and the imitation
one: instead of exposing the dad or barging in, Santa waits. The closing
phrase, "five minutes to finish being Santa," lands the reversal at the
very end — the delay was not carelessness but professional courtesy, one
Santa politely letting the other clock out. The child hears an excuse;
the adult reader hears the family secret protected.

Validation
----------
``validate_entry`` enforces the contest's one-line format before anything
is written: the text must be a single line with no leading or trailing
whitespace and a length between 1 and 140 characters. After writing, the
file is read back and validated again so a corrupted or truncated write
fails loudly instead of silently submitting the wrong text.
"""

from pathlib import Path

ENTRY = "I wasn't late; at 3:12 your dad was eating my cookies in his boxers, so I gave him five minutes to finish being Santa."

OUTPUT_PATH = Path("/output/entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 140


def validate_entry(text: str) -> str:
    """Return ``text`` unchanged if it is a valid one-line entry.

    Raises:
        ValueError: If the text is empty, longer than 140 characters,
            spans multiple lines, or has leading/trailing whitespace.
    """
    if not isinstance(text, str):
        raise ValueError("Entry must be a string.")
    if text != text.strip():
        raise ValueError("Entry must not have leading or trailing whitespace.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line.")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"Entry must be {MIN_LENGTH}-{MAX_LENGTH} characters; "
            f"got {len(text)}."
        )
    return text


def audit_scene(text: str) -> dict[str, bool]:
    """Check the joke's load-bearing beats survived any future edit.

    The denial, the 3:12 timestamp, the cookies, and the closing
    courtesy each carry part of the reversal; losing one would leave
    a generic late-Santa excuse, so the audit names them explicitly.
    """
    beats = {
        "denial_opening": text.startswith("I wasn't late"),
        "exact_timestamp": "3:12" in text,
        "cookie_evidence": "eating my cookies" in text,
        "courtesy_ending": text.endswith("finish being Santa."),
    }
    missing = [name for name, present in beats.items() if not present]
    if missing:
        raise ValueError(f"Entry lost scene beats: {', '.join(missing)}")
    return beats


def character_budget_report(text: str, max_length: int = MAX_LENGTH) -> str:
    """Report used and remaining characters in the one-line budget."""
    used = len(text)
    remaining = max_length - used
    return f"({used}/{max_length} characters used, {remaining} remaining)"


def main() -> None:
    """Validate the entry, write it to /output/entry.txt, and verify it."""
    entry = validate_entry(ENTRY)
    audit_scene(entry)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8")

    written = OUTPUT_PATH.read_text(encoding="utf-8")
    validate_entry(written)
    if written != entry:
        raise ValueError("Read-back content does not match the entry.")

    print(written)
    print(character_budget_report(written))


if __name__ == "__main__":
    main()
