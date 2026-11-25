# ffxiv-minion-tracker-cli

A local-first Python command-line tool for FFXIV players to log collected
minions — source, rarity, and acquisition date — with JSON storage, CSV
export, and a collection summary built on set logic.

Built with care by **Asdale Dynamics, LLC** (Indiana). Designed to be
beginner-friendly, tested, private, and free of hidden dependencies.

## What this is

`ffxiv-minion-tracker` keeps a personal record of the minions you've
collected in Final Fantasy XIV, right on your own computer. It stores
everything in a plain JSON file (no cloud account, no API keys, no
subscriptions, no game assets). You can:

- Log a minion with its name, source, rarity, and acquisition date
- List your collection, optionally filtered by source or rarity
- See a collection summary (totals, uniques, rarities, sources, duplicates)
- Export your collection to CSV (opens in any spreadsheet)

Nothing is ever sent over the internet. There are no keys, no accounts,
and no tracking.

## Fan project disclaimer

This is an unofficial fan project. It is not affiliated with or endorsed
by Square Enix, and it contains no game assets, art, or data extracted
from the game. All minion names and details are entered by you.

## Install

You need Python 3.8 or newer. No external packages are required —
everything uses the Python standard library.

```bash
# Clone or download this folder, then:
pip install .
```

This installs a `ffxiv-minion-tracker` command on your PATH. You can also
run it directly without installing:

```bash
python -m ffxiv_minion_tracker --help
```

## Where data lives

By default your minions are stored at:

```
./minions.json
```

That's a plain JSON file in your current folder. You can point the tool
at a different file with the `--store` option or the
`FFXIV_MINION_STORE` environment variable:

```bash
ffxiv-minion-tracker --store /path/to/my/minions.json list
export FFXIV_MINION_STORE=/path/to/my/minions.json
ffxiv-minion-tracker list
```

Nothing is ever sent over the internet. There are no keys, no accounts,
and no tracking.

## Commands

### `ffxiv-minion-tracker add` — log a new minion

```bash
ffxiv-minion-tracker add "Minion Name" --source "dungeon" --rarity rare \
  --notes "Purchased from vendor"
```

Valid rarities: `common`, `uncommon`, `rare`, `very_rare`, `legendary`.

Log a minion with a specific acquisition date:

```bash
ffxiv-minion-tracker add "Minion Name" --source "raid" --rarity legendary \
  --at "2026-01-15T20:30:00"
```

### `ffxiv-minion-tracker list` — view your collection

List every logged minion:

```bash
ffxiv-minion-tracker list
```

Output is tab-separated: id, acquisition date, rarity, source, name, notes.

### `ffxiv-minion-tracker stats` — collection summary

See set-based summary stats for your collection:

```bash
ffxiv-minion-tracker stats
```

Output looks like:

```
Total logged: 12
Unique minions: 11
Rarities logged: common, rare, very_rare
Missing rarities: uncommon, legendary
Duplicate names: Minion A

By rarity:
  rare: 4 - Minion A, Minion B, Minion C, Minion D
  ...

By source:
  dungeon: 3 - Minion A, Minion E, Minion F
  ...
```

The summary is computed with plain Python sets: unique names, rarity and
source groupings, duplicate detection, and missing-rarity coverage.

### `ffxiv-minion-tracker export` — save to CSV

Export everything to a CSV file:

```bash
ffxiv-minion-tracker export my_minions.csv
```

Print CSV to the terminal (pipe it anywhere):

```bash
ffxiv-minion-tracker export - | cat
```

## About

Created by **Asdale Dynamics, LLC** — beginner-friendly AI education,
books, and practical tools. Learn more at dylanasdale.github.io.

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.
