"""Tests for CSV export."""

import csv
import os
import tempfile

from ffxiv_minion_tracker.export import export_csv
from ffxiv_minion_tracker.models import MinionEntry


def test_export_csv_writes_rows():
    entries = [
        MinionEntry(
            name="A",
            source="dungeon",
            rarity="rare",
            acquired_at="2025-01-08T12:00:00",
            notes="a",
            id="1",
        ),
        MinionEntry(
            name="B",
            source="trial",
            rarity="common",
            acquired_at="2025-01-09T12:00:00",
            notes="",
            id="2",
        ),
    ]
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "out.csv")
        export_csv(entries, path)
        with open(path, newline="", encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh))
        assert len(rows) == 2
        assert rows[0]["name"] == "A"
        assert rows[0]["source"] == "dungeon"
        assert rows[0]["rarity"] == "rare"
        assert rows[1]["name"] == "B"
        assert rows[1]["source"] == "trial"


def test_export_csv_empty():
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "out.csv")
        export_csv([], path)
        with open(path, newline="", encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh))
        assert rows == []
