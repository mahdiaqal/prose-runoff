# ProseRunoff — Instant-Runoff Voting from Prose Ballots

**Contribution type**

Builder → Intelligent Contracts

## Description

ProseRunoff counts a commit-pinned election with ballots written in natural language. Validators independently fetch the complete source, verify its SHA-256, and transcribe the final ranked choices from each ballot. The contract compares the exact source text and all ordered rankings. The agreed rankings determine which choice is eliminated, where its ballots transfer, and who reaches a majority.

The contract records each round's totals, active majority threshold, transfers, and exhaustion. An unclear ballot blocks the count and identifies the entry for review. An elimination tie produces a tie result. Consumers can reproduce the tally from the published full-text record and normalized ballots.

The fixture is a fictional gallery election. It includes partial rankings, a superseded intention, and an explicit abstention. Eight direct tests cover evidence changes, ranking disagreements, transfer outcomes, tie handling, and exhaustion.

## Live verification

The first count finalized with validator disagreement and left the election pending after the leader treated a partial ballot as an abstention. The revised deployment counted the same source bytes and finalized with validator majority agreement. Its record matched all ten expected transcriptions. MAPS led the first round with four votes. Both TEXTILES ballots transferred to TOOLS, which won 5–4.

- [Repository](https://github.com/mahdiaqal/prose-runoff)
- [StudioNet contract](https://explorer-studio.genlayer.com/address/0x83D8E3de1Ce8581A9DF10649C76973766199DbA2)
- [Live proof and receipts](LIVE_PROOFS.md)
