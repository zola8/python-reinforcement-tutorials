from enum import Enum
from typing import NamedTuple


class Position(NamedTuple):
    row: int
    col: int


class CellType(Enum):
    # Define values as native integers so Enum's reverse-lookup works natively
    FREE = 0
    OBSTACLE = 1

    @property
    def char(self) -> str:
        """Return the ASCII character for this cell type."""
        if self is CellType.FREE:
            return "."
        if self is CellType.OBSTACLE:
            return "#"
        raise ValueError(f"No character defined for {self}")

    @classmethod
    def from_char(cls, char: str) -> "CellType":
        """Reverse lookup: get CellType from its ASCII character."""
        for member in cls:
            if member.char == char:
                return member
        raise ValueError(f"Unknown cell character: {char!r}")
