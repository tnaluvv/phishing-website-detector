"""A minimal training-support check, not a guarantee of prediction quality."""
from __future__ import annotations

from typing import TYPE_CHECKING
from urllib.parse import urlsplit

from .urls import normalize_url

if TYPE_CHECKING:
    from .data import Record


def url_category(url: str) -> str:
    """Group normalized URLs by structure; a query takes precedence over a path."""
    parts = urlsplit(normalize_url(url))
    if parts.query:
        return 'query'
    return 'root' if parts.path in ('', '/') else 'path'


def training_coverage(records: tuple[Record, ...]) -> dict:
    """Count independent domain groups from training records only.

    Callers must pass the training partition, never validation or test records.
    Record.group is the registered-domain grouping used to isolate partitions.
    """
    groups = {category: {'0': set(), '1': set()} for category in ('root', 'path', 'query')}
    for record in records:
        groups[url_category(record.url)][str(record.label)].add(record.group)
    return {
        category: {label: len(domains) for label, domains in labels.items()}
        for category, labels in groups.items()
    }


def unsupported_reason(url: str, coverage: dict, minimum_domains: int = 5) -> str | None:
    """Explain insufficient support in either class, treating missing counts as zero."""
    category = url_category(url)
    counts = coverage.get(category, {})
    legitimate = counts.get('0', 0)
    phishing = counts.get('1', 0)
    if legitimate < minimum_domains or phishing < minimum_domains:
        return (
            f'Insufficient training coverage for {category} URLs: '
            f'{legitimate} legitimate and {phishing} phishing independent domains; '
            f'at least {minimum_domains} per class are required.'
        )
    return None
