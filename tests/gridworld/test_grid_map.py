import numpy as np
import pytest

from gridworld.cell_type import CellType
from gridworld.cell_type import Position
from gridworld.exceptions import CellOccupiedError
from gridworld.exceptions import OutOfBoundsError
from gridworld.grid_map import GridMap


# ==========================================
# GridMap Initialization Tests
# ==========================================
class TestGridMapInit:
    def test_valid_initialization(self):
        grid = GridMap(rows=5, cols=10)
        assert grid.rows == 5
        assert grid.cols == 10
        assert grid.data.shape == (5, 10)
        assert np.all(grid.data == CellType.FREE.value)

    def test_invalid_dimensions(self):
        with pytest.raises(ValueError, match="rows and cols must be positive"):
            GridMap(rows=0, cols=5)
        with pytest.raises(ValueError, match="rows and cols must be positive"):
            GridMap(rows=5, cols=-1)


# ==========================================
# Start and End Points Tests
# ==========================================
class TestStartEndPoints:
    def test_set_start_valid(self):
        grid = GridMap(rows=5, cols=5)
        pos = Position(2, 2)
        grid.set_start(pos)
        assert grid.start == pos

    def test_set_start_out_of_bounds(self):
        grid = GridMap(rows=5, cols=5)
        with pytest.raises(OutOfBoundsError):
            grid.set_start(Position(5, 5))

    def test_set_start_on_obstacle(self):
        grid = GridMap(rows=5, cols=5)
        grid.set_cell(Position(1, 1), CellType.OBSTACLE)
        with pytest.raises(CellOccupiedError, match="obstacle"):
            grid.set_start(Position(1, 1))

    def test_set_start_on_end(self):
        grid = GridMap(rows=5, cols=5)
        grid.add_end(Position(3, 3))
        with pytest.raises(CellOccupiedError, match="already an end point"):
            grid.set_start(Position(3, 3))

    def test_add_end_valid(self):
        grid = GridMap(rows=5, cols=5)
        pos1 = Position(1, 1)
        pos2 = Position(2, 2)
        grid.add_end(pos1)
        grid.add_end(pos2)
        assert pos1 in grid.ends
        assert pos2 in grid.ends

    def test_add_end_out_of_bounds(self):
        grid = GridMap(rows=5, cols=5)
        with pytest.raises(OutOfBoundsError):
            grid.add_end(Position(-1, 0))

    def test_add_end_on_start(self):
        grid = GridMap(rows=5, cols=5)
        grid.set_start(Position(0, 0))
        with pytest.raises(CellOccupiedError, match="is the start point"):
            grid.add_end(Position(0, 0))

    def test_add_end_duplicate(self):
        grid = GridMap(rows=5, cols=5)
        grid.add_end(Position(2, 2))
        with pytest.raises(CellOccupiedError, match="already an end point"):
            grid.add_end(Position(2, 2))


# ==========================================
# Cell Manipulation & Walkability Tests
# ==========================================
class TestCellManipulation:
    def test_set_cell_valid(self):
        grid = GridMap(rows=3, cols=3)
        grid.set_cell(Position(1, 1), CellType.OBSTACLE)
        assert grid.data[1, 1] == CellType.OBSTACLE.value

    def test_set_cell_out_of_bounds(self):
        grid = GridMap(rows=3, cols=3)
        with pytest.raises(OutOfBoundsError):
            grid.set_cell(Position(3, 3), CellType.OBSTACLE)

    def test_set_cell_on_start(self):
        grid = GridMap(rows=3, cols=3)
        grid.set_start(Position(1, 1))
        with pytest.raises(CellOccupiedError, match="Cannot change terrain"):
            grid.set_cell(Position(1, 1), CellType.OBSTACLE)

    def test_is_walkable(self):
        grid = GridMap(rows=3, cols=3)
        grid.set_cell(Position(1, 1), CellType.OBSTACLE)
        assert grid.is_walkable(Position(0, 0)) is True
        assert grid.is_walkable(Position(1, 1)) is False
        assert grid.is_walkable(Position(5, 5)) is False  # Out of bounds


# ==========================================
# Neighbors Tests
# ==========================================
class TestNeighbors:
    def test_center_neighbors(self):
        grid = GridMap(rows=3, cols=3)
        neighbors = grid.get_neighbors(Position(1, 1))
        assert len(neighbors) == 4
        assert Position(0, 1) in neighbors
        assert Position(2, 1) in neighbors
        assert Position(1, 0) in neighbors
        assert Position(1, 2) in neighbors

    def test_corner_neighbors(self):
        grid = GridMap(rows=3, cols=3)
        neighbors = grid.get_neighbors(Position(0, 0))
        assert len(neighbors) == 2
        assert Position(0, 1) in neighbors
        assert Position(1, 0) in neighbors

    def test_neighbors_with_obstacles(self):
        grid = GridMap(rows=3, cols=3)
        grid.set_cell(Position(0, 1), CellType.OBSTACLE)
        grid.set_cell(Position(1, 0), CellType.OBSTACLE)
        neighbors = grid.get_neighbors(Position(0, 0))
        assert len(neighbors) == 0


# ==========================================
# String Parsing & Rendering Tests
# ==========================================
class TestStringParsing:
    def test_from_string_valid(self):
        # The string "#S#\n#E#" has 2 rows and 3 columns
        art = """
#S#
#E#
""".strip()
        grid = GridMap.from_string(art)

        assert grid.rows == 2
        assert grid.cols == 3

        # S is at row 0, col 1
        assert grid.start == Position(0, 1)

        # E is at row 1, col 1
        assert Position(1, 1) in grid.ends

        assert grid.data[0, 0] == CellType.OBSTACLE.value
        # Start/End positions remain FREE in the underlying data array
        assert grid.data[0, 1] == CellType.FREE.value

    def test_from_string_invalid_char(self):
        art = "SXE"
        with pytest.raises(ValueError, match="invalid character"):
            GridMap.from_string(art)

    def test_from_string_jagged_rows(self):
        art = "S.\n..#"
        with pytest.raises(ValueError, match="equal length"):
            GridMap.from_string(art)

    def test_render_roundtrip(self):
        art = """
#S#
#E#
""".strip()
        grid = GridMap.from_string(art)
        rendered = grid.render()
        assert rendered == art


# ==========================================
# File I/O Tests
# ==========================================
class TestFileIO:
    def test_save_and_load_roundtrip(self, tmp_path):
        """Test saving a map to a file and loading it back perfectly."""
        file_path = tmp_path / "test_map.txt"

        art = """
#S#
#E#
""".strip()
        grid = GridMap.from_string(art)

        # Save to file
        grid.save_to_file(file_path)
        assert file_path.exists()

        # Load from file
        loaded_grid = GridMap.from_file(file_path)

        # Verify everything matches
        assert loaded_grid.rows == grid.rows
        assert loaded_grid.cols == grid.cols
        assert loaded_grid.start == grid.start
        assert loaded_grid.ends == grid.ends
        assert np.array_equal(loaded_grid.data, grid.data)

    def test_load_nonexistent_file(self, tmp_path):
        """Test that loading a missing file raises FileNotFoundError."""
        file_path = tmp_path / "nonexistent.txt"
        with pytest.raises(FileNotFoundError, match="File not found"):
            GridMap.from_file(file_path)
