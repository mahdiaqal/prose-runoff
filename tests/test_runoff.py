import hashlib
import json
import re
import sys
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
COORDINATE = "mahdiaqal/prose-runoff/" + "a" * 40 + "/fixtures/gallery-election.json"
URL = "https://raw.githubusercontent.com/" + COORDINATE
BODY = (ROOT / "fixtures" / "gallery-election.json").read_bytes()
DIGEST = hashlib.sha256(BODY).hexdigest()
RANKINGS = [
    ["MAPS", "TOOLS"], ["MAPS", "TEXTILES"], ["MAPS"], ["MAPS"],
    ["TOOLS", "MAPS"], ["TOOLS"], ["TOOLS", "TEXTILES"],
    ["TEXTILES", "TOOLS"], ["TEXTILES", "TOOLS", "MAPS"], [],
]


@pytest.fixture
def election(direct_deploy):
    contract = direct_deploy(str(ROOT / "contracts/ProseRunoff.py"), COORDINATE, DIGEST)
    return contract, sys.modules[type(contract._instance).__module__]


def mock(vm, rankings, body=BODY, *, reverse=False):
    vm.clear_mocks()
    vm.mock_web(re.escape(URL) + "$", {
        "method": "GET", "response": {"status": 200, "headers": {}, "body": body},
    })
    entries = list(enumerate(rankings, 1))
    if reverse:
        entries.reverse()
    vm.mock_llm(".*PROSE RUNOFF BALLOT TRANSCRIPTION.*", json.dumps({
        "rankings": {str(index): ranking for index, ranking in entries},
    }))


def test_transfer_changes_the_leader(election, direct_vm):
    contract, _ = election
    assert contract.get_count()["result"]["status"] == "PENDING"
    mock(direct_vm, RANKINGS)
    assert contract.count() == "ELECTED"
    assert direct_vm.run_validator()
    record = contract.get_count()
    assert record["source"].encode() == BODY
    assert record["rankings"] == RANKINGS
    assert record["result"] == {
        "status": "ELECTED", "winner": "TOOLS", "rounds": [
            {"totals": {"MAPS": 4, "TOOLS": 3, "TEXTILES": 2}, "active": 9, "exhausted": 0,
             "majority": 5, "eliminated": "TEXTILES", "transfers": {"TOOLS": 2}, "newly_exhausted": 0},
            {"totals": {"MAPS": 4, "TOOLS": 5}, "active": 9, "exhausted": 0, "majority": 5},
        ],
    }
    direct_vm.clear_mocks()
    assert contract.count() == "ELECTED"
    assert contract.get_count() == record


def test_validator_compares_exact_rankings_and_source(election, direct_vm):
    contract, _ = election
    mock(direct_vm, RANKINGS)
    contract.count()
    assert direct_vm.run_validator()
    mock(direct_vm, RANKINGS, reverse=True)
    assert direct_vm.run_validator()
    mock(direct_vm, [["MAPS", "TEXTILES"], *RANKINGS[1:]])
    assert not direct_vm.run_validator()
    mock(direct_vm, RANKINGS, BODY + b" ")
    assert not direct_vm.run_validator()


def test_unresolved_ballot_blocks_the_tally(election, direct_vm):
    contract, _ = election
    mock(direct_vm, [None, *RANKINGS[1:]])
    assert contract.count() == "REVIEW_REQUIRED"
    assert direct_vm.run_validator()
    assert contract.get_count()["result"] == {
        "status": "REVIEW_REQUIRED", "ballots": [0], "rounds": [],
    }


@pytest.mark.parametrize("ranking", [["MAPS", "MAPS"], ["MISSING"], [False]])
def test_invalid_output_leaves_election_pending(election, direct_vm, ranking):
    contract, _ = election
    mock(direct_vm, [ranking, *RANKINGS[1:]])
    with direct_vm.expect_revert("Election acquisition or transcription failed"):
        contract.count()
    assert contract.get_count()["result"]["status"] == "PENDING"


def test_elimination_tie_and_explicit_abstention(election):
    _, module = election
    tied = module.instant_runoff(["A", "B", "C"], [["A"], ["B"], ["C"], []])
    assert tied["status"] == "ELIMINATION_TIE"
    assert tied["tied"] == ["A", "B", "C"]
    assert tied["rounds"][0]["active"] == 3
    empty = module.instant_runoff(["A", "B"], [[], []])
    assert empty["status"] == "NO_ACTIVE_BALLOTS"


def test_exhaustion_changes_active_majority_threshold(election):
    _, module = election
    result = module.instant_runoff(["A", "B", "C", "D"], [
        ["A"], ["A"], ["A"], ["A"],
        ["B"], ["B"], ["B"],
        ["C", "B"], ["C", "B"],
        ["D"],
    ])
    assert [record["majority"] for record in result["rounds"]] == [6, 5, 5]
    assert result["rounds"][0]["newly_exhausted"] == 1
    assert result["rounds"][1]["exhausted"] == 1
    assert result["rounds"][1]["transfers"] == {"B": 2}
    assert result["winner"] == "B"
