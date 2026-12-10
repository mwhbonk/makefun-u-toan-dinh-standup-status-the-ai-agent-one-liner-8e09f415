"""Standup Status: The AI Agent One-Liner.

Writes one funny, fresh AI-agent standup status (at most 160 characters)
to /output/entry.txt. Deterministic: no clock, no randomness, no network.

The line is a real standup report in the agent's own voice: what it
shipped (214 deploys before coffee), what it is working on (rewriting its
own error messages to sound less panicked), and what is blocking it (the
human keeps asking if it is sure). The blocker is the punchline: the
machine did the work, the human is the bottleneck.
"""

import os

ENTRY = (
    "Shipped 214 deploys before coffee, now rewriting my own error "
    "messages to sound less panicked, blocked: the human keeps asking "
    "if I'm sure."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, over the cap"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
