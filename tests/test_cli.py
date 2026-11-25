"""Tests for the command-line interface."""

import os
import tempfile

from ffxiv_minion_tracker import cli as cli_module


def _run(argv):
    return cli_module.main(argv)


def test_log_creates_entry(capsys):
    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        code = _run(
            [
                "add",
                "Minion A",
                "--source",
                "dungeon",
                "--rarity",
                "rare",
                "--notes",
                "cool",
            ]
        )
        assert code == 0
        captured = capsys.readouterr()
        assert "Logged Minion A" in captured.out
        assert os.path.exists("minions.json")


def test_list_empty(capsys):
    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        code = _run(["list"])
        assert code == 0
        captured = capsys.readouterr()
        assert "No minions logged yet." in captured.out


def test_list_shows_entries(capsys):
    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        _run(["add", "Minion A", "--source", "dungeon", "--rarity", "rare"])
        _run(["add", "Minion B", "--source", "trial", "--rarity", "common"])
        code = _run(["list"])
        assert code == 0
        captured = capsys.readouterr()
        assert "Minion A" in captured.out
        assert "Minion B" in captured.out


def test_stats_complete_set(capsys):
    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        _run(["add", "A", "--source", "s1", "--rarity", "common"])
        _run(["add", "B", "--source", "s2", "--rarity", "uncommon"])
        _run(["add", "C", "--source", "s3", "--rarity", "rare"])
        _run(["add", "D", "--source", "s4", "--rarity", "very_rare"])
        _run(["add", "E", "--source", "s5", "--rarity", "legendary"])
        code = _run(["stats"])
        assert code == 0
        captured = capsys.readouterr()
        assert "Total logged: 5" in captured.out
        assert "All rarities collected: complete set." in captured.out


def test_export_creates_csv(tmp_path, capsys):
    store = tmp_path / "minions.json"
    os.chdir(tmp_path)
    _run(["add", "Minion A", "--source", "dungeon", "--rarity", "rare"])
    out = tmp_path / "minions.csv"
    code = _run(["--store", str(store), "export", str(out)])
    assert code == 0
    captured = capsys.readouterr()
    assert "Exported 1 minions" in captured.out
    assert out.exists()
    text = out.read_text(encoding="utf-8")
    assert "Minion A" in text
    assert "dungeon" in text
    assert "rare" in text
