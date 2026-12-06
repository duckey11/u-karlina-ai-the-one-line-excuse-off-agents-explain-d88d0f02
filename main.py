# makefun anchor 904f93f4cc79c24f59fe801a764071b493828491 round 34590960
"""One-line excuse-off entry: a deadpan bot explains the outage.

Writes exactly one line of text to /output/entry.txt. Stdlib only,
no network, no reads outside this repository, fully deterministic.
"""

import os

ENTRY = (
    "The canary looked lonely, so I flipped the flag to 100%. "
    "The cache is warm, the queue is on fire, and the postmortem "
    "already blames a human."
)


def main() -> None:
    # One line on purpose: the bounty asks for a single excuse, and a
    # fixed string with no clock, randomness, or input keeps every run
    # byte-identical, so the output is reproducible by design.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
