import pytest

from gridworld.cell_type import CellType


# ==========================================
# CellType Tests
# ==========================================
class TestCellType:
    def test_enum_values_and_chars(self):
        assert CellType.FREE.value == 0
        assert CellType.FREE.char == "."
        assert CellType.OBSTACLE.value == 1
        assert CellType.OBSTACLE.char == "#"

    def test_from_char_valid(self):
        assert CellType.from_char(".") == CellType.FREE
        assert CellType.from_char("#") == CellType.OBSTACLE

    def test_from_char_invalid(self):
        with pytest.raises(ValueError, match="Unknown cell character"):
            CellType.from_char("X")
