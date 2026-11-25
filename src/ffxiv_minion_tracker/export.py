"""CSV export for minion entries."""

from __future__ import annotations

import csv

from .models import MinionEntry


def export_csv(entries: list[MinionEntry], path: str) -> None:
    """Write minion entries to a CSV file at ``path``."""
    fieldnames = ["id", "name", "source", "rarity", "acquired_at", "notes"]
    with open(path, "w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        for entry in entries:
            writer.writerow(entry.to_dict())
