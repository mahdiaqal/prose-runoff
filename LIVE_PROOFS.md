# StudioNet verification

## Verified deployment

StudioNet finalized the revised deployment and count with validator majority agreement. The deployed code matched the published source. The onchain record contained the exact pinned source and the expected transcriptions for all ten ballots.

| Round | MAPS | TEXTILES | TOOLS | Result |
| --- | ---: | ---: | ---: | --- |
| 1 | 4 | 2 | 3 | TEXTILES eliminated. Both ballots transferred to TOOLS. |
| 2 | 4 | — | 5 | TOOLS reached the majority threshold of five. |

- [Deployed contract](https://explorer-studio.genlayer.com/address/0x83D8E3de1Ce8581A9DF10649C76973766199DbA2)
- [Deployment receipt](https://explorer-studio.genlayer.com/transactions/0x14c69b1b038554cee7b2d5cacbb9add0112a896d40a91295913e138f6f9b3558)
- [Count receipt](https://explorer-studio.genlayer.com/transactions/0x5830b82473b20a563859884142983d7b3af4d2944e8f128bf59937ac52f623ac)
- [Exact election source](https://github.com/mahdiaqal/prose-runoff/blob/6b16dc5717d595c497c892a04e14216637395686/fixtures/gallery-election.json)
- [Receipt data, recorded rankings and tally](PROOFS.json)

Run `npm ci` and `node scripts/live.mjs --verify-only` to check the receipts and onchain data.

## First version

The leader's transcription treated ballot 4 as an abstention. That ballot expressed one final preference for `MAPS`, with the other choices left unranked. The transaction finalized with `MAJORITY_DISAGREE` and the contract still reported `PENDING`. The revised prompt numbers each ballot and explicitly distinguishes a single ranked choice from full abstention. Both deployments use byte-identical ballot files.

- [Original count receipt](https://explorer-studio.genlayer.com/transactions/0x07ae68a6b5c190f343197f05672da99e3df644e3d315199928c7d08790f1c0d7)
- [Original deployment and observed transcription](FIRST_ATTEMPT.json)
