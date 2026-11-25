"""Tests for set-based logic over minion collections."""

from ffxiv_minion_tracker.models import RARITIES, MinionEntry
from ffxiv_minion_tracker.sets import (
    covers_all_rarities,
    duplicates,
    missing_rarities,
    rarity_groups,
    source_groups,
    unique_rarities,
    unique_sources,
)


def _entry(name, source, rarity):
    return MinionEntry(
        name=name,
        source=source,
        rarity=rarity,
        acquired_at="2025-01-08T12:00:00",
    )


def test_unique_sources_is_a_set():
    entries = [
        _entry("A", "dungeon", "common"),
        _entry("B", "trial", "common"),
        _entry("C", "dungeon", "rare"),
    ]
    assert unique_sources(entries) == {"dungeon", "trial"}


def test_unique_rarities_is_a_set():
    entries = [
        _entry("A", "s", "common"),
        _entry("B", "s", "rare"),
        _entry("C", "s", "common"),
    ]
    assert unique_rarities(entries) == {"common", "rare"}


def test_rarity_groups():
    entries = [
        _entry("A", "s", "rare"),
        _entry("B", "s", "common"),
        _entry("C", "s", "rare"),
    ]
    groups = rarity_groups(entries)
    assert groups == {"rare": {"A", "C"}, "common": {"B"}}


def test_source_groups():
    entries = [
        _entry("A", "dungeon", "common"),
        _entry("B", "trial", "common"),
        _entry("C", "dungeon", "rare"),
    ]
    groups = source_groups(entries)
    assert groups == {"dungeon": {"A", "C"}, "trial": {"B"}}


def test_duplicates():
    entries = [
        _entry("A", "s", "common"),
        _entry("B", "s", "common"),
        _entry("A", "s", "rare"),
        _entry("C", "s", "common"),
        _entry("B", "s", "rare"),
    ]
    assert duplicates(entries) == {"A", "B"}


def test_duplicates_empty_when_unique():
    entries = [
        _entry("A", "s", "common"),
        _entry("B", "s", "rare"),
    ]
    assert duplicates(entries) == set()


def test_missing_rarities():
    entries = [
        _entry("A", "s", "common"),
        _entry("B", "s", "rare"),
    ]
    missing = missing_rarities(entries)
    assert missing == RARITIES - {"common", "rare"}


def test_missing_rarities_empty_when_complete():
    entries = [
        _entry("A", "s", "common"),
        _entry("B", "s", "uncommon"),
        _entry("C", "s", "rare"),
        _entry("D", "s", "very_rare"),
        _entry("E", "s", "legendary"),
    ]
    assert missing_rarities(entries) == set()


def test_covers_all_rarities():
    complete = [
        _entry("A", "s", "common"),
        _entry("B", "s", "uncommon"),
        _entry("C", "s", "rare"),
        _entry("D", "s", "very_rare"),
        _entry("E", "s", "legendary"),
    ]
    assert covers_all_rarities(complete) is True

    incomplete = [
        _entry("A", "s", "common"),
        _entry("B", "s", "rare"),
    ]
    assert covers_all_rarities(incomplete) is False


def test_empty_collection():
    assert unique_sources([]) == set()
    assert unique_rarities([]) == set()
    assert rarity_groups([]) == {}
    assert source_groups([]) == {}
    assert duplicates([]) == set()
    assert missing_rarities([]) == set(RARITIES)
    assert covers_all_rarities([]) is False
