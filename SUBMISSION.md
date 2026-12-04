# ProseRunoff — Instant-Runoff Voting from Prose Ballots

**Contribution type**

Builder → Intelligent Contracts

## Description

ProseRunoff counts a commit-pinned election with ballots written in natural language. Validators independently fetch the complete source, verify its SHA-256, and transcribe the final ranked choices from each ballot. The contract compares the exact source text and all ordered rankings. The agreed rankings determine which choice is eliminated, where its ballots transfer, and who reaches a majority.

The contract records each round's totals, active majority threshold, transfers, and exhaustion. An unclear ballot blocks the count and identifies the entry for review. An elimination tie produces a tie result. Consumers can reproduce the tally from the published full-text record and normalized ballots.

The fixture is a fictional gallery election. It includes partial rankings, a superseded intention, and an explicit abstention. Eight direct tests cover evidence changes, ranking disagreements, transfer outcomes, tie handling, and exhaustion.
