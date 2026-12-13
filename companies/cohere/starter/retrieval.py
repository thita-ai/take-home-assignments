"""Tiny retrieval helper for a question-answering prototype (practice task, not Cohere's assignment)."""
import math
import re


def tokenize(text):
    return re.findall(r"[a-z0-9]+", text.lower())


def chunk(text, size, overlap=0):
    """Split text into chunks of at most `size` words, consecutive chunks sharing `overlap` words."""
    words = text.split()
    if size <= overlap:
        raise ValueError("size must exceed overlap")
    step = size - overlap
    return [" ".join(words[i:i + size]) for i in range(0, max(len(words), 1), step) if words[i:i + size]]


class Index:
    def __init__(self, docs):
        self.docs = list(docs)
        self.tokens = [tokenize(d) for d in self.docs]
        n = len(self.docs)
        df = {}
        for toks in self.tokens:
            for t in set(toks):
                df[t] = df.get(t, 0) + 1
        self.idf = {t: math.log(1 + n / c) for t, c in df.items()}

    def search(self, query, k=3):
        """Return up to k (doc_index, score) pairs, best first. Baseline: plain TF-IDF sum."""
        q = tokenize(query)
        scored = []
        for i, toks in enumerate(self.tokens):
            s = sum(toks.count(t) * self.idf.get(t, 0.0) for t in q)
            if s > 0:
                scored.append((i, s))
        scored.sort(key=lambda x: (-x[1], x[0]))
        return scored[:k]
