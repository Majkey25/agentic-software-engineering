"""Page 138. See which bad implementations a test for repeated calls misses."""
from itertools import product


def unchanged(state, target):
    return state.copy()


def mark_all(state, target):
    return dict.fromkeys(state, True)


def mark_one(state, target):
    return {**state, target: True}


def evaluate(mark):
    repeatable = True
    correct_effect = True
    for a, b, target in product((False, True), (False, True), ("A", "B")):
        before = {"A": a, "B": b}
        once = mark(before.copy(), target)
        twice = mark(once.copy(), target)
        repeatable &= twice == once
        other = "B" if target == "A" else "A"
        correct_effect &= (once.keys() == before.keys()
                           and once[target] is True and once[other] == before[other])
    return repeatable, correct_effect


if __name__ == "__main__":
    for candidate in (unchanged, mark_all, mark_one):
        repeat, effect = evaluate(candidate)
        print(f"{candidate.__name__:10} repeat={repeat}  correct effect={effect}")
    if [evaluate(fn) for fn in (unchanged, mark_all, mark_one)] != [
        (True, False), (True, False), (True, True)
    ]:
        raise SystemExit("Unexpected result. Check the rule and the examples.")
