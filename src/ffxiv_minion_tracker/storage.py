"""Local JSON storage for minion entries."""

from __future__ import annotations

import json
import os

from .models import MinionEntry


class Storage:
    """Reads and writes minion entries to a local JSON file."""

    def __init__(self, path: str) -> None:
        self.path = path

    def load(self) -> list[MinionEntry]:
        """Load all minion entries from the JSON file.

        Returns an empty list if the file does not exist or is empty.
        """
        if not os.path.exists(self.path):
            return []
        try:
            with open(self.path, encoding="utf-8") as fh:
                data = json.load(fh)
        except (json.JSONDecodeError, ValueError):
            return []
        if not isinstance(data, list):
            return []
        entries: list[MinionEntry] = []
        for item in data:
            try:
                entries.append(MinionEntry.from_dict(item))
            except (KeyError, TypeError, ValueError):
                continue
        return entries

    def save(self, entries: list[MinionEntry]) -> None:
        """Write all minion entries to the JSON file."""
        data = [entry.to_dict() for entry in entries]
        directory = os.path.dirname(self.path)
        if directory and not os.path.exists(directory):
            os.makedirs(directory, exist_ok=True)
        with open(self.path, "w", encoding="utf-8") as fh:
            json.dump(data, fh, indent=2)

    def add(self, entry: MinionEntry) -> MinionEntry:
        """Append an entry and persist it. Returns the entry with an id."""
        entries = self.load()
        if entry.id is None:
            entry.id = str(len(entries) + 1)
        entries.append(entry)
        self.save(entries)
        return entry
