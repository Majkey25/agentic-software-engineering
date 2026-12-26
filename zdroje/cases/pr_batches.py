"""Replay a partial PR inventory offline. All revisions and times are synthetic."""
import unittest
from dataclasses import dataclass


@dataclass(frozen=True)
class PullRequest:
    number: int
    head: str
    passed_at: str
    approved_at: str


def valid_revision(value):
    return isinstance(value, str) and bool(value.strip())


class Inventory:
    def __init__(self, expected):
        self.expected = expected
        self.saved = {}
        self.retry_at = {}

    def due(self, now):
        return [key for key in self.expected
                if key not in self.saved and now >= self.retry_at.get(key, 0)]

    def receive(self, key, now, status, data, reset=None):
        if key not in self.due(now):
            raise ValueError("Unexpected or premature response")
        if status == 429 and reset is not None and reset > now:
            self.retry_at[key] = reset
            return
        if status != 200 or not isinstance(data, list):
            raise ValueError("Expected a successful batch response")
        if not all(isinstance(item, PullRequest) and valid_revision(item.head) for item in data):
            raise ValueError("Invalid PR record")
        numbers = [item.number for item in data]
        if len(set(numbers)) != len(numbers) or set(numbers) != self.expected[key]:
            raise ValueError("Missing, duplicate or unexpected PR")
        self.saved[key] = tuple(data)
        self.retry_at.pop(key, None)

    def recount(self, live_heads):
        if self.saved.keys() != self.expected.keys():
            raise ValueError("Incomplete inventory")
        rows = [item for batch in self.saved.values() for item in batch]
        if len(rows) != len(live_heads) or {r.number for r in rows} != live_heads.keys():
            raise ValueError("The live PR list differs. Reconcile it before counting.")
        if not all(valid_revision(head) for head in live_heads.values()):
            raise ValueError("Unknown live revision")
        return {r.number: (r.passed_at == r.head == live_heads[r.number],
                           r.approved_at == r.head == live_heads[r.number]) for r in rows}


def example():
    inventory = Inventory({"A": {41}, "B": {42}, "C": {43}})
    # Three requests were in flight. Two finished before the rate-limit response.
    inventory.receive("A", 0, 200, [PullRequest(41, "a1", "a1", "a1")])
    inventory.receive("C", 1, 200, [PullRequest(43, "c1", "c1", "c1")])
    inventory.receive("B", 2, 429, {"error": "try later"}, reset=12)
    return inventory


def finish(inventory):
    inventory.receive("B", 12, 200, [PullRequest(42, "b2", "b2", "b1")])
    return inventory.recount({41: "a1", 42: "b2", 43: "c2"})


class TestInventory(unittest.TestCase):
    def test_only_missing_batch_returns_after_reset(self):
        inventory = example()
        self.assertEqual(inventory.retry_at, {"B": 12})
        self.assertEqual(inventory.due(11), [])
        self.assertEqual(inventory.due(12), ["B"])
        with self.assertRaises(ValueError):
            inventory.recount({41: "a1", 43: "c1"})
        self.assertEqual(finish(inventory),
                         {41: (True, True), 42: (True, False), 43: (False, False)})
        self.assertFalse(inventory.retry_at)

    def test_bad_data_cannot_fill_the_gap(self):
        row = PullRequest(42, "b2", "b2", "b2")
        for data in ({"error": "timeout"}, [], [None], [row, row]):
            inventory = example()
            with self.assertRaises(ValueError):
                inventory.receive("B", 12, 200, data)
            self.assertEqual(inventory.due(12), ["B"])

    def test_new_pr_changes_the_scope(self):
        inventory = example()
        finish(inventory)
        with self.assertRaises(ValueError):
            inventory.recount({41: "a1", 42: "b2", 43: "c2", 44: "d1"})

    def test_missing_revisions_cannot_match(self):
        for missing in ("", "  ", None):
            inventory = Inventory({"A": {41}})
            with self.assertRaises(ValueError):
                inventory.receive("A", 0, 200, [PullRequest(41, missing, missing, missing)])
            inventory.receive("A", 1, 200, [PullRequest(41, "a1", "", "")])
            with self.assertRaises(ValueError):
                inventory.recount({41: missing})
            self.assertEqual(inventory.recount({41: "a1"}), {41: (False, False)})


if __name__ == "__main__":
    state = example()
    print("Batches due at 11 and 12:", state.due(11), state.due(12))
    for number, (passed, approved) in sorted(finish(state).items()):
        print(f"PR {number}   current check: {passed}   current approval: {approved}")
    print("False means current evidence is missing. Other merge conditions are not tested.")
