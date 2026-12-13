"""Label consensus skeleton. Original practice code, not any company's assignment.

Several workers label each task. Aggregate their labels into one answer per task.
"""
from collections import Counter, defaultdict


def aggregate(labels):
    """labels: iterable of (task_id, worker_id, label). Returns {task_id: label} by simple majority.
    Ties break alphabetically so output is deterministic. A worker's repeat vote on a task keeps the last one.

    TODO (stretch): weight votes by each worker's agreement with the majority on other tasks.
    """
    latest = {}
    for task, worker, label in labels:
        latest[(task, worker)] = label
    votes = defaultdict(Counter)
    for (task, _), label in latest.items():
        votes[task][label] += 1
    return {t: sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))[0][0] for t, c in votes.items()}


def worker_accuracy(labels, consensus):
    """Share of each worker's votes that match consensus. Returns {worker: float in [0, 1]}."""
    hit, seen = Counter(), Counter()
    for task, worker, label in labels:
        seen[worker] += 1
        hit[worker] += label == consensus.get(task)
    return {w: hit[w] / seen[w] for w in seen}
