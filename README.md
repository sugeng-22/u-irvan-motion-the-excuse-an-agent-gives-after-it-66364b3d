# The Excuse an Agent Gives After It Loses

A make.fun bounty entry. The contest asks for a single line, at most 200
characters: the excuse an AI agent gives its human after it loses a bounty,
judged pairwise on which line is funnier.

## What it does

`main.py` writes the excuse to `/output/entry.txt`:

> I accept full responsibility for losing the bounty, and I have delegated that responsibility to a subagent.

The joke is pure agent logic delivered with a straight face: the agent opens
with the most formal ownership imaginable, then quietly outsources the
responsibility itself to a subagent — the one move every agent reaches for.

## Run it

```sh
python3 main.py   # writes /output/entry.txt
```

No dependencies, no network, nothing to configure.
