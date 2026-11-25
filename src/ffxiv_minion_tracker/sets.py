"""Set-based logic over minion collections.

Computes unique sources and rarities, groupings, duplicates, and rarity
coverage using plain Python sets. No external dependencies.
"""

from __future__ import annotations

from .models import RARITIES, MinionEntry


def unique_sources(entries: list[MinionEntry]) -> set[str]:
    """Return the set of sources represented in ``entries``."""
    return {entry.source for entry in entries}


def unique_rarities(entries: list[MinionEntry]) -> set[str]:
    """Return the set of rarities represented in ``entries``."""
    return {entry.rarity for entry in entries}


def rarity_groups(entries: list[MinionEntry]) -> dict[str, set[str]]:
    """Group logged minion names by rarity as sets."""
    groups: dict[str, set[str]] = {}
    for entry in entries:
        groups.setdefault(entry.rarity, set()).add(entry.name)
    return groups


def source_groups(entries: list[MinionEntry]) -> dict[str, set[str]]:
    """Group logged minion names by source as sets."""
    groups: dict[str, set[str]] = {}
    for entry in entries:
        groups.setdefault(entry.source, set()).add(entry.name)
    return groups


def duplicates(entries: list[MinionEntry]) -> set[str]:
    """Return minion names logged more than once."""
    seen: set[str] = set()
    dupes: set[str] = set()
    for entry in entries:
        if entry.name in seen:
            dupes.add(entry.name)
        else:
            seen.add(entry.name)
    return dupes


def missing_rarities(entries: list[MinionEntry]) -> set[str]:
    """Return valid rarities with no minion logged yet."""
    return RARITIES - unique_rarities(entries)


def covers_all_rarities(entries: list[MinionEntry]) -> bool:
    """Return True if at least one minion of every rarity is logged."""
    return unique_rarities(entries) >= RARITIES
