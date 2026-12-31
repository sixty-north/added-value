from collections.abc import Mapping, Sequence

from more_itertools import mark_ends


def _is_branch(value):
    return isinstance(value, (Mapping, Sequence)) and not isinstance(value, (str, bytes, bytearray))


def _children(branch):
    """Yield a label and optional subtree for each child in collection order."""
    mapping = isinstance(branch, Mapping)
    items = branch.items() if mapping else enumerate(branch)
    for key, value in items:
        if _is_branch(value):
            label = str(key) if mapping else f"[{key}]"
            yield label, value
        else:
            label = f"{key}: {value}" if mapping else str(value)
            yield label, None


def format_tree(obj, root="."):
    """Display nested mappings and sequences as a tree, one item per line.

    Raises:
        TypeError: If the root is not a mapping or non-string sequence.
        ValueError: If a collection contains itself directly or indirectly.
    """
    if not _is_branch(obj):
        raise TypeError("Expected a mapping or sequence for the root of the tree")

    # Track only the current path: a shared subtree can appear in several places.
    ancestors = {id(obj)}
    stack = [(obj, mark_ends(_children(obj)), "")]
    lines = [root]
    while stack:
        branch, children, prefix = stack[-1]
        try:
            _, last, (label, subtree) = next(children)
        except StopIteration:
            ancestors.remove(id(branch))
            stack.pop()
            continue

        connector = "└── " if last else "├── "
        lines.append(prefix + connector + label.replace("\r", r"\r").replace("\n", r"\n"))
        if subtree is not None:
            if id(subtree) in ancestors:
                raise ValueError("Cannot display a tree containing a cycle")
            ancestors.add(id(subtree))
            indent = "    " if last else "│   "
            stack.append((subtree, mark_ends(_children(subtree)), prefix + indent))

    return "\n".join(lines)
