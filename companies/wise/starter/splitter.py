"""Shared-expense settlement skeleton. Original practice code, not any company's assignment.

Money is Decimal, never float. Amounts have two decimal places (cents).
"""
from decimal import Decimal, ROUND_HALF_EVEN

CENT = Decimal("0.01")


def cents(amount):
    return Decimal(amount).quantize(CENT, rounding=ROUND_HALF_EVEN)


class Group:
    def __init__(self, members):
        self.members = list(members)
        self.entries = []             # append-only journal: one tuple per expense

    def add_expense(self, payer, amount, participants):
        """Record that `payer` paid `amount` for `participants`, split equally.

        Returns {member: share}. Unknown members raise KeyError and record nothing.
        Baseline: each share is amount / n rounded on its own, so the shares may not add up to the amount.
        TODO (requirement 2): shares must sum to exactly the amount.
        TODO (requirement 3): optional weights.
        """
        for m in [payer, *participants]:
            if m not in self.members:
                raise KeyError(m)
        amount = cents(amount)
        share = cents(amount / len(participants))
        shares = {m: share for m in participants}
        self.entries.append(("expense", payer, amount, dict(shares)))
        return shares

    def balances(self):
        """Net balance per member: positive means the group owes them. TODO (requirement 4)."""
        raise NotImplementedError

    def settle_up(self):
        """TODO (requirement 5): list of (from, to, amount) transfers that zero every balance."""
        raise NotImplementedError
