"""Synthetic Biological Decipher Key illustration. Run with Python 3.10+."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Record:
    claim: str
    tier: int
    result: str


def decide(claim, records):
    eligible = [r for r in records if r.claim == claim and
                type(r.tier) is int and 1 <= r.tier <= 6 and
                r.result in ('POSITIVE', 'NEGATIVE_NULL')]
    if not eligible:
        return 'UNKNOWN_ABSTAIN'
    best = min(r.tier for r in eligible)
    outcomes = {r.result for r in eligible if r.tier == best}
    return outcomes.pop() if len(outcomes) == 1 else 'CONTRADICTORY'


cases = {
    'No measurements': [],
    'Genetics only': [Record('genetic', 4, 'POSITIVE')],
    'Model only': [Record('drug', 6, 'POSITIVE')],
    'Explicit null outranks model': [Record('drug', 1, 'NEGATIVE_NULL'),
                                      Record('drug', 6, 'POSITIVE')],
    'Conflicting trials': [Record('drug', 1, 'NEGATIVE_NULL'),
                           Record('drug', 1, 'POSITIVE')],
}

if __name__ == '__main__':
    for label, rows in cases.items():
        print(label, '->', decide('drug', rows))
