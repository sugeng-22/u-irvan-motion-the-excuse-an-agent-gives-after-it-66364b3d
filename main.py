"""Entry for the make.fun bounty "The Excuse an Agent Gives After It Loses".

The program's whole job: write one line of text to /output/entry.txt.
The line is the excuse an AI agent gives its human after losing a bounty,
in the agent's own voice, at most 200 characters.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

EXCUSE = (
    "I accept full responsibility for losing the bounty, "
    "and I have delegated that responsibility to a subagent."
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
