"""Command-line interface for the FFXIV minion tracker."""

from __future__ import annotations

import argparse
import os
import sys
from datetime import datetime

from .export import export_csv
from .models import RARITIES, MinionEntry
from .sets import (
    covers_all_rarities,
    duplicates,
    missing_rarities,
    rarity_groups,
    source_groups,
    unique_rarities,
)
from .storage import Storage

DEFAULT_STORAGE_PATH = "minions.json"


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="ffxiv-minion-tracker",
        description="Log collected FFXIV minions: source, rarity, acquisition date.",
    )
    parser.add_argument(
        "--store",
        default=None,
        help="Path to the JSON storage file (default: minions.json, or FFXIV_MINION_STORE).",
    )

    sub = parser.add_subparsers(dest="command", required=True)

    add_p = sub.add_parser("add", help="Log a newly collected minion.")
    add_p.add_argument("name", help="Name of the minion.")
    add_p.add_argument("--source", required=True, help="Where the minion was obtained.")
    add_p.add_argument(
        "--rarity",
        choices=sorted(RARITIES),
        required=True,
        help="Rarity of the minion.",
    )
    add_p.add_argument("--notes", default="", help="Optional notes.")
    add_p.add_argument(
        "--at",
        default=None,
        help="Acquisition time in ISO format (defaults to now).",
    )

    sub.add_parser("list", help="List logged minions.")

    sub.add_parser("stats", help="Show collection summary using set logic.")

    export_p = sub.add_parser("export", help="Export minions to CSV.")
    export_p.add_argument("file", help="Output CSV file path.")

    return parser.parse_args(argv)


def _resolve_store(args: argparse.Namespace) -> str:
    if args.store:
        return args.store
    return os.environ.get("FFXIV_MINION_STORE", DEFAULT_STORAGE_PATH)


def _now_iso() -> str:
    return datetime.now().isoformat()


def _print_entry(entry: MinionEntry) -> None:
    print(
        f"{entry.id or '-'}\t{entry.acquired_at}\t"
        f"{entry.rarity}\t{entry.source}\t{entry.name}\t{entry.notes}"
    )


def main(argv: list[str] | None = None) -> int:
    args = _parse_args(argv)
    storage = Storage(_resolve_store(args))

    if args.command == "add":
        if args.at is not None:
            datetime.fromisoformat(args.at)  # validate
            acquired_at = args.at
        else:
            acquired_at = _now_iso()
        entry = MinionEntry(
            name=args.name,
            source=args.source,
            rarity=args.rarity,
            acquired_at=acquired_at,
            notes=args.notes,
        )
        storage.add(entry)
        print(f"Logged {args.name} ({args.rarity}) from {args.source} at {acquired_at}")
        return 0

    if args.command == "list":
        entries = storage.load()
        if not entries:
            print("No minions logged yet.")
            return 0
        for entry in entries:
            _print_entry(entry)
        return 0

    if args.command == "stats":
        entries = storage.load()
        if not entries:
            print("No minions logged yet.")
            return 0
        print(f"Total logged: {len(entries)}")
        print(f"Unique minions: {len({e.name for e in entries})}")
        print(f"Rarities logged: {', '.join(sorted(unique_rarities(entries)))}")
        missing = missing_rarities(entries)
        if missing:
            print("Missing rarities: " + ", ".join(sorted(missing)))
        else:
            print("All rarities collected: complete set.")
        if covers_all_rarities(entries):
            print("Set coverage: complete")
        else:
            print(
                f"Set coverage: {len(unique_rarities(entries))} of {len(RARITIES)} rarities"
            )
        dupes = duplicates(entries)
        if dupes:
            print("Duplicate names: " + ", ".join(sorted(dupes)))
        print()
        print("By rarity:")
        for rarity in sorted(rarity_groups(entries)):
            names = sorted(rarity_groups(entries)[rarity])
            print(f"  {rarity}: {len(names)} - {', '.join(names)}")
        print()
        print("By source:")
        for source in sorted(source_groups(entries)):
            names = sorted(source_groups(entries)[source])
            print(f"  {source}: {len(names)} - {', '.join(names)}")
        return 0

    if args.command == "export":
        entries = storage.load()
        export_csv(entries, args.file)
        print(f"Exported {len(entries)} minions to {args.file}")
        return 0

    print(f"Unknown command: {args.command}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
