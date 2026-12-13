"""Friend suggestions on an undirected graph given as {user: set(friends)}."""


def suggest(graph, user, k=5):
    """Baseline: rank non-friends by number of mutual friends; ties broken by name."""
    mine = graph.get(user, set())
    counts = {}
    for friend in mine:
        for other in graph.get(friend, set()):
            if other != user and other not in mine:
                counts[other] = counts.get(other, 0) + 1
    ranked = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
    return [name for name, _ in ranked[:k]]
