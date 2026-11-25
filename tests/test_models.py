"""Tests for data models."""

import pytest

from ffxiv_minion_tracker.models import RARITIES, MinionEntry


def test_valid_minion_entry():
    entry = MinionEntry(
        name="Minion",
        source="dungeon",
        rarity="rare",
        acquired_at="2025-01-08T12:00:00",
        notes="hello",
    )
    assert entry.name == "Minion"
    assert entry.rarity == "rare"


def test_all_valid_rarities_accepted():
    for rarity in sorted(RARITIES):
        entry = MinionEntry(
            name="M", source="s", rarity=rarity, acquired_at="2025-01-01T00:00:00"
        )
        assert entry.rarity == rarity


def test_empty_name_raises():
    with pytest.raises(ValueError):
        MinionEntry(
            name="", source="s", rarity="common", acquired_at="2025-01-01T00:00:00"
        )


def test_empty_source_raises():
    with pytest.raises(ValueError):
        MinionEntry(
            name="M", source="", rarity="common", acquired_at="2025-01-01T00:00:00"
        )


def test_invalid_rarity_raises():
    with pytest.raises(ValueError):
        MinionEntry(
            name="M", source="s", rarity="bogus", acquired_at="2025-01-01T00:00:00"
        )


def test_to_dict_roundtrip():
    entry = MinionEntry(
        name="M",
        source="s",
        rarity="rare",
        acquired_at="2025-01-01T00:00:00",
        notes="n",
        id="1",
    )
    d = entry.to_dict()
    assert d["name"] == "M"
    restored = MinionEntry.from_dict(d)
    assert restored.name == entry.name
    assert restored.notes == "n"
    assert restored.id == "1"


def test_from_dict_missing_optional_defaults():
    d = {
        "name": "M",
        "source": "s",
        "rarity": "common",
        "acquired_at": "2025-01-01T00:00:00",
    }
    entry = MinionEntry.from_dict(d)
    assert entry.notes == ""
    assert entry.id is None
