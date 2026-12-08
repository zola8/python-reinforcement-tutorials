import numpy as np

from gridworld.cell_type import CellType
from gridworld.grid_map import GridMap
from gridworld.layers.base_layer import Layer

default_colors = {
    "background": (255, 255, 255),  # White
    "obstacle": (0, 0, 0),  # Black
    "start": (0, 255, 0),  # Green
    "end": (0, 0, 255),  # Red
}


class TerrainLayer(Layer):
    """Draws the base terrain colors (Free, Obstacle, Start, End)."""

    def __init__(self, colors: dict | None = None):
        self.colors = {**default_colors, **(colors or {})}

    def draw(self, canvas: np.ndarray, grid: GridMap, cell_size: int) -> None:
        # 1. Fill background
        canvas[:] = self.colors["background"]

        # 2. Draw obstacles
        for r in range(grid.rows):
            for c in range(grid.cols):
                if grid.data[r, c] == CellType.OBSTACLE.value:
                    self._fill_cell(canvas, r, c, self.colors["obstacle"], cell_size)

        # 3. Draw start
        if grid.start:
            self._fill_cell(canvas, grid.start.row, grid.start.col, self.colors["start"], cell_size)

        # 4. Draw ends
        for pos in grid.ends:
            self._fill_cell(canvas, pos.row, pos.col, self.colors["end"], cell_size)

    def _fill_cell(self, canvas: np.ndarray, r: int, c: int, color: tuple, cell_size: int) -> None:
        y1, y2 = r * cell_size, (r + 1) * cell_size
        x1, x2 = c * cell_size, (c + 1) * cell_size
        canvas[y1:y2, x1:x2] = color
