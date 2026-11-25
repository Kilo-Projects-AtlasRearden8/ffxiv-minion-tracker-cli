"""Tests for storage (JSON persistence)."""

import json
import os
import tempfile

from ffxiv_minion_tracker.models import MinionEntry
from ffxiv_minion_tracker.storage import Storage


def _entry(name="Minion", source="dungeon", rarity="common", notes=""):
    return MinionEntry(
        name=name,
        source=source,
        rarity=rarity,
        acquired_at="2025-01-08T12:00:00",
        notes=notes,
    )


def test_save_and_load_roundtrip():
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "minions.json")
        storage = Storage(path)
        storage.add(_entry("Minion A", "dungeon", "common"))
        storage.add(_entry("Minion B", "trial", "rare"))
        entries = storage.load()
        assert len(entries) == 2
        assert entries[0].name == "Minion A"
        assert entries[1].rarity == "rare"


def test_load_missing_file_returns_empty():
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "minions.json")
        storage = Storage(path)
        assert storage.load() == []


def test_load_corrupt_file_returns_empty():
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "minions.json")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write("{not valid json")
        storage = Storage(path)
        assert storage.load() == []


def test_load_creates_dir_if_needed():
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "nested", "dir", "minions.json")
        storage = Storage(path)
        storage.add(_entry())
        assert os.path.exists(path)
        data = storage.load()
        assert len(data) == 1


def test_invalid_entry_skipped_on_load():
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "minions.json")
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(
                [
                    {
                        "name": "Good",
                        "source": "s",
                        "rarity": "common",
                        "acquired_at": "2025-01-01T00:00:00",
                    },
                    {
                        "name": "Bad",
                        "source": "s",
                        "rarity": "bogus",
                        "acquired_at": "2025-01-01T00:00:00",
                    },
                ],
                fh,
            )
        storage = Storage(path)
        entries = storage.load()
        assert len(entries) == 1
        assert entries[0].name == "Good"


def test_add_assigns_id():
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "minions.json")
        storage = Storage(path)
        entry = _entry()
        entry.id = None
        returned = storage.add(entry)
        assert returned.id is not None
        loaded = storage.load()
        assert loaded[0].id == returned.id
