"""Standard-library-only helpers for parsing comma-separated labels."""

from __future__ import annotations


def parse_labels(value: str) -> list[str]:
    """Normalize a comma-separated label string.

    Trims surrounding whitespace, drops empty entries, and removes
    case-insensitive duplicates while preserving the first spelling
    and the original order.
    """
    labels: list[str] = []
    seen: set[str] = set()
    for raw in value.split(","):
        label = raw.strip()
        if not label:
            continue
        key = label.casefold()
        if key in seen:
            continue
        seen.add(key)
        labels.append(label)
    return labels
