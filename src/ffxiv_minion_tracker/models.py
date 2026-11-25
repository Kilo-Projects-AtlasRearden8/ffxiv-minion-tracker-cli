"""Data models for FFXIV minion tracking."""

from __future__ import annotations

from dataclasses import asdict, dataclass

RARITIES = frozenset({"common", "uncommon", "rare", "very_rare", "legendary"})


@dataclass
class MinionEntry:
    """A single logged minion."""

    name: str
    source: str
    rarity: str
    acquired_at: str
    notes: str = ""
    id: str | None = None

    def __post_init__(self) -> None:
        if not self.name or not self.name.strip():
            raise ValueError("minion name must not be empty")
        if not self.source or not self.source.strip():
            raise ValueError("source must not be empty")
        if self.rarity not in RARITIES:
            raise ValueError(
                f"Unknown rarity {self.rarity!r}. "
                f"Valid rarities: {', '.join(sorted(RARITIES))}"
            )

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> MinionEntry:
        return cls(
            name=data["name"],
            source=data["source"],
            rarity=data["rarity"],
            acquired_at=data["acquired_at"],
            notes=data.get("notes", ""),
            id=data.get("id"),
        )
