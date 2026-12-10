#!/usr/bin/env python3
"""One-sentence entry for make.fun's "One Sentence to Grow AgentQuest" bounty.

The program writes a single growth idea for AgentQuest -- one sentence,
1-240 characters -- to /output/entry.txt. Pure standard library only.

The idea: a badge mint forgives one missed daily check-in. Each mint
protects the holder's streak, which gives them a concrete reason to mint
the next badge and to come back tomorrow -- tying badge mints and daily
check-ins into one loop instead of two separate habits.
"""

import os

SENTENCE = (
    "Minting a badge forgives one missed daily check-in, so each mint "
    "protects the holder's streak and gives them a reason to mint the "
    "next badge and come back tomorrow."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = SENTENCE
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file holds exactly the sentence, byte for byte.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
