from pathlib import Path

import numpy as np

from .cell_type import CellType
from .cell_type import Position
from .exceptions import CellOccupiedError
from .exceptions import OutOfBoundsError


class GridMap:
    """A 2D terrain grid holding start/end points for pathfinding."""

    def __init__(self, rows: int, cols: int) -> None:
        if rows <= 0 or cols <= 0:
            raise ValueError("rows and cols must be positive")
        # NumPy shape is (rows, cols) which matches (height, width)
        self._grid = np.full((rows, cols), CellType.FREE.value, dtype=np.int8)
        self._start: Position | None = None
        self._ends: set[Position] = set()

    @property
    def data(self) -> np.ndarray:
        """Return a copy of the terrain matrix (shape: rows x cols)."""
        return self._grid.copy()

    @property
    def rows(self) -> int:
        return self._grid.shape[0]

    @property
    def cols(self) -> int:
        return self._grid.shape[1]

    # Aliases for backward compatibility if needed
    @property
    def height(self) -> int:
        return self.rows

    @property
    def width(self) -> int:
        return self.cols

    @property
    def start(self) -> Position | None:
        return self._start

    @property
    def ends(self) -> tuple[Position, ...]:
        """End points as an immutable tuple to protect internal state."""
        return tuple(self._ends)

    def set_start(self, pos: Position) -> None:
        """Set the (single) start point. Re-calling replaces the old start."""
        self._require_in_bounds(pos)
        self._require_not_obstacle(pos)
        if pos in self._ends:
            raise CellOccupiedError(f"position {pos} is already an end point")
        self._start = pos

    def add_end(self, pos: Position) -> None:
        """Add an end point. Multiple end points are allowed."""
        self._require_in_bounds(pos)
        self._require_not_obstacle(pos)
        if pos == self._start:
            raise CellOccupiedError(f"position {pos} is the start point")
        if pos in self._ends:
            raise CellOccupiedError(f"position {pos} is already an end point")
        self._ends.add(pos)

    def set_cell(self, pos: Position, cell_type: CellType) -> None:
        """Dynamically change the terrain of a specific cell."""
        self._require_in_bounds(pos)
        if pos == self._start or pos in self._ends:
            raise CellOccupiedError("Cannot change terrain on start or end points")
        self._grid[pos.row, pos.col] = cell_type.value

    def is_walkable(self, pos: Position) -> bool:
        """Check if a position is within bounds and not an obstacle."""
        if not (0 <= pos.row < self.rows and 0 <= pos.col < self.cols):
            return False
        return bool(self._grid[pos.row, pos.col] != CellType.OBSTACLE.value)

    def get_neighbors(self, pos: Position) -> list[Position]:
        """Return valid, walkable neighboring positions (4-way movement)."""
        self._require_in_bounds(pos)
        neighbors = []
        # Up, Down, Left, Right (drow, dcol)
        for drow, dcol in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nrow, ncol = pos.row + drow, pos.col + dcol
            neighbor = Position(nrow, ncol)
            if self.is_walkable(neighbor):
                neighbors.append(neighbor)
        return neighbors

    @classmethod
    def from_string(cls, art: str) -> "GridMap":
        """Build a grid map from ASCII art."""
        rows = art.strip("\n").split("\n")
        if not rows or any(len(row) != len(rows[0]) for row in rows):
            raise ValueError("ASCII art rows must be non-empty and equal length")

        num_rows = len(rows)
        num_cols = len(rows[0])
        grid_map = cls(rows=num_rows, cols=num_cols)

        for r, row_str in enumerate(rows):
            for c, char in enumerate(row_str):
                pos = Position(r, c)
                if char == "S":
                    grid_map.set_start(pos)
                elif char == "E":
                    grid_map.add_end(pos)
                else:
                    try:
                        cell = CellType.from_char(char)
                    except ValueError:
                        raise ValueError(
                            f"invalid character {char!r} at position {pos}"
                        ) from None
                    if cell is CellType.OBSTACLE:
                        grid_map._grid[r, c] = cell.value
        return grid_map

    def render(self) -> str:
        """Return the map as ASCII art (multi-line string)."""
        return "\n".join(
            "".join(self._cell_char(Position(r, c)) for c in range(self.cols))
            for r in range(self.rows)
        )

    def print_map(self) -> None:
        print(self.render())

    def __str__(self) -> str:
        return self.render()

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}(rows={self.rows}, "
            f"cols={self.cols}, start={self._start}, ends={self.ends})"
        )

    @classmethod
    def from_file(cls, file_path: str | Path) -> "GridMap":
        """Load a grid map from a text file containing ASCII art."""
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {path}")

        with path.open("r", encoding="utf-8") as f:
            art = f.read()
        return cls.from_string(art)

    def save_to_file(self, file_path: str | Path) -> None:
        """Save the grid map to a text file as ASCII art."""
        path = Path(file_path)
        with path.open("w", encoding="utf-8") as f:
            f.write(self.render())

    # --- Internal validation helpers ---
    def _cell_char(self, pos: Position) -> str:
        """Character for one cell; endpoint markers override terrain."""
        if pos == self._start:
            return "S"
        if pos in self._ends:
            return "E"

        cell_value = int(self._grid[pos.row, pos.col])
        return CellType(cell_value).char

    def _require_in_bounds(self, pos: Position) -> None:
        if not (0 <= pos.row < self.rows and 0 <= pos.col < self.cols):
            raise OutOfBoundsError(
                f"position {pos} is outside the grid ({self.rows} x {self.cols})"
            )

    def _require_not_obstacle(self, pos: Position) -> None:
        if self._grid[pos.row, pos.col] == CellType.OBSTACLE.value:
            raise CellOccupiedError(f"position {pos} is an obstacle")
