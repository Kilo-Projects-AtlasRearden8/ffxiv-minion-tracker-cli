# STATUS

ffxiv-minion-tracker-cli — Python CLI for FFXIV players to log collected
minions (source, rarity, acquisition date) with local JSON storage and CSV
export. Built by Asdale Dynamics, LLC.

## What was built

A local-first, standard-library-only Python CLI (requires Python 3.8+):

- `src/ffxiv_minion_tracker/models.py` — `MinionEntry` dataclass (name,
  source, rarity, acquired_at, notes, id) with validation; valid rarities are
  `common`, `uncommon`, `rare`, `very_rare`, `legendary`.
- `src/ffxiv_minion_tracker/sets.py` — set logic over collections: unique
  sources/rarities, rarity and source groupings, duplicate detection, missing
  rarities, full-set coverage.
- `src/ffxiv_minion_tracker/storage.py` — `Storage`: read/write minion
  entries to a local JSON file (missing/corrupt files degrade to empty).
- `src/ffxiv_minion_tracker/export.py` — CSV export of all entries.
- `src/ffxiv_minion_tracker/cli.py` — commands: `add`, `list`, `stats`,
  `export`. Storage path defaults to `./minions.json`, overridable with
  `--store` or the `FFXIV_MINION_STORE` environment variable.
- `src/ffxiv_minion_tracker/__main__.py` — `python -m ffxiv_minion_tracker`.
- `tests/` — 30 tests: models, set logic, storage, export, CLI.
- `pyproject.toml` — setuptools build, `ffxiv-minion-tracker` console script,
  pytest + ruff configuration.
- `README.md` — install, usage, command reference, fan-project disclaimer,
  Asdale Dynamics, LLC credit, MIT license line.
- `LICENSE` — MIT, "Copyright (c) 2026 Asdale Dynamics, LLC".
- `.gitignore` — Python, distribution, and `minions.json` data file.

No game assets, no network access, no API keys, no secrets. Fan project, not
affiliated with Square Enix.

## How to run it

```bash
# Create a virtual environment and install the package:
python3 -m venv .venv
source .venv/bin/activate
pip install -e .

# Or run without installing:
python -m ffxiv_minion_tracker --help

# Commands:
ffxiv-minion-tracker add "Minion Name" --source dungeon --rarity rare --notes "first"
ffxiv-minion-tracker list
ffxiv-minion-tracker stats
ffxiv-minion-tracker export my_minions.csv
```

Storage path: `./minions.json` by default, or `--store PATH`, or
`FFXIV_MINION_STORE=PATH`.

## Verification results

- Build: `pip install -e .` succeeds (setuptools, src layout).
- Tests: `pytest` — 30 passed (models, set logic, storage, export, CLI).
- Lint: `ruff check` — clean.
- Format: `ruff format --check` — clean.
- CLI end-to-end: `add`, `list`, `stats`, `export`, `python -m` entry point,
  `--store` override, `FFXIV_MINION_STORE` env var, invalid rarity rejection
  (exit 2), and CSV export output all verified manually.

## Known gaps

- No filtering of `list` by rarity/source (stats covers grouping instead).
- No delete command for individual entries.
- IDs are simple sequential strings, not UUIDs.
- Rarity scale is tracker-defined, not an official FFXIV attribute.
- No test coverage for the `add` invalid-rarity CLI path (argparse handles it).
- No packaging config beyond setuptools (no wheels/sdist published; no GitHub
  Actions, per project rules).
