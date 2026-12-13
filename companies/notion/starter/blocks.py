"""A block tree, the data shape behind a page editor. Standard library only.

Every block has an id, a type ("page", "heading", "text", "todo"), text, optional `checked`, and ordered children.
Baseline: build a tree, find a block, render it to Markdown.
Stretch: move() with cycle protection, and undo.
"""
from dataclasses import dataclass, field


@dataclass
class Block:
    id: str
    type: str
    text: str = ""
    checked: bool = False
    children: list = field(default_factory=list)


def find(root, block_id):
    if root.id == block_id:
        return root
    for c in root.children:
        hit = find(c, block_id)
        if hit:
            return hit
    return None


def to_markdown(root, depth=0):
    lines = []
    for c in root.children:
        pad = "  " * depth
        if c.type == "heading":
            lines.append(f"{pad}# {c.text}")
        elif c.type == "todo":
            lines.append(f"{pad}- [{'x' if c.checked else ' '}] {c.text}")
        else:
            lines.append(f"{pad}- {c.text}")
        sub = to_markdown(c, depth + 1)
        if sub:
            lines.append(sub)
    return "\n".join(lines)


def move(root, block_id, new_parent_id, index):
    raise NotImplementedError("stretch goal")
