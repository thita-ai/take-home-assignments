"""An identity-check case desk. Standard library only. Original practice code, not Revolut's assignment.

A case is opened when a customer submits documents. A reviewer is assigned, then decides it.
States: submitted -> in_review -> approved | rejected | needs_info;  needs_info -> submitted (customer resubmits).
Approved and rejected are final. A reviewer may hold at most MAX_ACTIVE cases in review at once.

Baseline: open, assign, decide, resubmit, with the transition rules and the reviewer cap checked.
Stretch: idempotency keys (a retried decision must not fail or apply twice) and an all-or-nothing batch assignment.
"""

MAX_ACTIVE = 2
DECISIONS = {"approve": "approved", "reject": "rejected", "request_info": "needs_info"}


class CaseError(Exception):
    pass


class Desk:
    def __init__(self):
        self.state = {}      # case_id -> state
        self.reviewer = {}   # case_id -> reviewer while in_review
        self.log = []        # (case_id, from_state, to_state)

    def open_case(self, case_id):
        if not case_id:
            raise CaseError("case id required")
        if case_id in self.state:
            raise CaseError("case exists")
        self.state[case_id] = "submitted"

    def load(self, reviewer):
        """Cases this reviewer currently has in review."""
        return sum(1 for r in self.reviewer.values() if r == reviewer)

    def assign(self, case_id, reviewer):
        self._need(case_id)
        if not reviewer:
            raise CaseError("reviewer required")
        if self.state[case_id] != "submitted":
            raise CaseError("only a submitted case can be assigned")
        if self.load(reviewer) >= MAX_ACTIVE:
            raise CaseError("reviewer is at capacity")
        self._move(case_id, "in_review")
        self.reviewer[case_id] = reviewer

    def decide(self, case_id, reviewer, decision, key=None):
        self._need(case_id)
        if decision not in DECISIONS:
            raise CaseError("unknown decision")
        if self.state[case_id] != "in_review":
            raise CaseError("case is not in review")
        if self.reviewer[case_id] != reviewer:
            raise CaseError("case belongs to another reviewer")
        del self.reviewer[case_id]
        self._move(case_id, DECISIONS[decision])

    def resubmit(self, case_id):
        self._need(case_id)
        if self.state[case_id] != "needs_info":
            raise CaseError("only a case that needs info can be resubmitted")
        self._move(case_id, "submitted")

    def batch_assign(self, requests):
        raise NotImplementedError("stretch goal: all-or-nothing assignment of [(case_id, reviewer), ...]")

    def _need(self, case_id):
        if case_id not in self.state:
            raise CaseError("unknown case")

    def _move(self, case_id, new):
        self.log.append((case_id, self.state[case_id], new))
        self.state[case_id] = new
