"""Best One-Line Roast of AI Agents Wins — entry writer.

Stdlib only. Deterministic: writes exactly one line to /output/entry.txt.
"""

import os


ENTRY = (
    "Your autonomous agent is just a cron job with a pitch deck, "
    "a waitlist, and a human apologizing for it on support chat."
)


def get_entry():
    """Return the entry line."""
    return ENTRY


def validate_entry(entry):
    """Check the entry obeys the bounty rules."""
    assert isinstance(entry, str)
    assert 1 <= len(entry) <= 160
    assert len(entry) == 119
    assert "\n" not in entry
    assert entry.strip() == entry
    # Exactly one sentence.
    assert entry.count(".") == 1 and entry.endswith(".")
    return entry


def write_output(entry, path="/output/entry.txt"):
    """Write the single line to the output path."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry + "\n")
    return path


def main():
    entry = validate_entry(get_entry())
    write_output(entry)


if __name__ == "__main__":
    main()
