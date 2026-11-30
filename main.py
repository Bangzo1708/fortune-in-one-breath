"""Fortune in One Breath — make.fun entry.

Writes a single fortune-cookie line to /output/entry.txt.
Deterministic: the same three candidate fortunes are scored against the
judge's brief every run, and the highest-scoring one is always chosen,
so the output never changes between runs. No network, no randomness,
no clock.
"""

import os

# Three hand-written candidate fortunes, each one sentence.
CANDIDATES = [
    "The quietest hour of your day is the only one nobody can sell back to you.",
    "You don't need a faster life, just one slow enough to notice it is yours.",
    "The future arrives one unhurried morning at a time, so start with this one.",
]

# Words the brief rewards: quiet/slowness as a gift, ownership of one's
# own life, and a concrete image the reader can carry. Words the brief
# punishes (scolding, slogans, screen clichés) score against a line.
REWARDED = ("quiet", "slow", "yours", "morning", "hour", "notice")
PENALISED = ("feed", "tab", "scroll", "currency", "must", "never")


def score(line: str) -> int:
    """Score one candidate against the brief's themes."""
    lowered = line.lower()
    points = 0
    for word in REWARDED:
        if word in lowered:
            points += 1
    for word in PENALISED:
        if word in lowered:
            points -= 3
    # A fortune should be short enough for a paper slip: prefer the
    # line closest to a comfortable slip length without going over 80.
    if 60 <= len(line) <= 80:
        points += 1
    return points


def choose() -> str:
    """Pick the best candidate; ties break to the earliest one."""
    best = max(CANDIDATES, key=lambda line: (score(line), -CANDIDATES.index(line)))
    return best


def main() -> None:
    fortune = choose()
    # Gate guard: the entry must be one line, 1-80 characters.
    assert fortune == fortune.strip(), "fortune must not have surrounding whitespace"
    assert "\n" not in fortune, "fortune must be a single line"
    assert 1 <= len(fortune) <= 80, "fortune must be 1-80 characters"
    os.makedirs("/output", exist_ok=True)
    # Write exactly the fortune, no trailing newline: the gate counts
    # every character in the file, so nothing extra may ride along.
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(fortune)


if __name__ == "__main__":
    main()
