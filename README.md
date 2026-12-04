# ProseRunoff

ProseRunoff counts a published election whose ballots are written in natural language. Deploy with a commit-pinned GitHub JSON path and its SHA-256. The file contains two to six named choices and one to sixteen ballot texts. Anyone can call `count()` to count the pinned election. The first accepted result is immutable.

The leader and validators independently fetch the complete file, verify its exact bytes, and transcribe each numbered ballot's final preference order using the listed choice codes. The validator compares the source text and every complete ranking after normalizing ballot IDs into source order. Partial rankings are valid. Explicit abstentions are empty lists. An unresolved ballot produces `REVIEW_REQUIRED` with its index and no tally.

The count uses instant-runoff voting. A majority requires more than half of the continuing ballots. The uniquely lowest choice is eliminated and ballots transfer to the next continuing choice or become exhausted. A tie for elimination produces `ELIMINATION_TIE` and lists the tied choices. Each round records totals, the majority threshold, and any transfers.

Use `get_count()` to retrieve the pinned source, exact rankings, and tally trace. The fixture contains a fictional gallery election. The publisher supplies the ballot population and any separate voter eligibility checks.

```sh
pip install -r requirements-dev.txt
genvm-lint check contracts/ProseRunoff.py
python -m pytest tests -q
```

[StudioNet verification](LIVE_PROOFS.md) · [Submission text](SUBMISSION.md)
