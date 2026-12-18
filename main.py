"""Two Hours Late, One Perfect Excuse — deterministic entry program.

Writes one short text message to the boss after waking up two hours
late to /output/entry.txt. No network, no randomness, no time input:
every run produces exactly the same bytes.
"""

import os

ENTRY = (
    "Sorry, just woke up. The neighbor's toddler hid my shoes in his "
    "toy oven and demanded four crackers for their release. Running in now."
)


def main() -> None:
    # Kit gate: 1-180 characters; brief: under 25 words.
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert len(ENTRY.split()) < 25, len(ENTRY.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
