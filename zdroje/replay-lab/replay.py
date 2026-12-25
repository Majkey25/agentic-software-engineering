"""A deterministic PR-check replay. No credentials, subprocesses or network."""
from dataclasses import dataclass
import unittest


@dataclass
class Witness:
    head: str | None = None
    status: str | None = None
    next_read: int = 0

    def change_head(self, revision: str) -> None:
        if revision != self.head:
            self.head, self.status = revision, None

    def record_check(self, revision: str, verdict: str) -> None:
        if verdict not in {"pass", "fail"}:
            raise ValueError(f"Unknown verdict: {verdict!r}")
        if self.head is not None and revision == self.head:
            self.status = verdict

    def rate_limited(self, retry_at: int) -> None:
        self.next_read = max(self.next_read, retry_at)

    def can_read(self, now: int) -> bool:
        return now >= self.next_read

    def describe(self) -> str:
        if self.head is None:
            return "head unknown; checks unverified"
        if self.status is None:
            return f"{self.head}: waiting for a check on this revision"
        return f"{self.head}: check {self.status}; other merge gates not evaluated"


class TestWitness(unittest.TestCase):
    def test_passing_previous_revision_is_not_current_evidence(self) -> None:
        state = Witness()
        state.change_head("A")
        state.record_check("A", "pass")
        state.change_head("B")
        state.record_check("A", "pass")
        self.assertIn("waiting", state.describe())
        state.record_check("B", "fail")
        state.record_check("A", "pass")
        self.assertIn("B: check fail", state.describe())

    def test_throttle_is_not_cleared_by_new_head(self) -> None:
        state = Witness()
        state.rate_limited(12)
        state.change_head("B")
        self.assertFalse(state.can_read(11))
        self.assertTrue(state.can_read(12))

    def test_shorter_wait_cannot_clear_existing_limit(self) -> None:
        state = Witness()
        state.rate_limited(12)
        state.rate_limited(6)
        self.assertFalse(state.can_read(6))

    def test_a_green_check_is_not_merge_authorization(self) -> None:
        state = Witness()
        state.change_head("C")
        state.record_check("C", "pass")
        self.assertIn("other merge gates not evaluated", state.describe())


def demo() -> None:
    state = Witness()
    state.change_head("A")
    state.record_check("A", "pass")
    print(state.describe())
    state.rate_limited(12)
    state.change_head("B")
    state.record_check("A", "pass")
    print(state.describe())
    print(f"Read allowed at t=11: {state.can_read(11)}")
    if state.can_read(12):
        state.record_check("B", "fail")
    print(state.describe())


if __name__ == "__main__":
    demo()
