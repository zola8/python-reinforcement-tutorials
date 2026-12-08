# gridworld/renderer.py
from pathlib import Path

import cv2
import numpy as np

from .cell_type import CellType
from .grid_map import GridMap

# Default BGR colors for OpenCV
default_colors = {
    "background": (255, 255, 255),  # White
    "obstacle": (0, 0, 0),  # Black
    "start": (0, 255, 0),  # Green
    "end": (0, 0, 255),  # Red
    "grid_line": (200, 200, 200),  # Light Gray
}


class GridMapImageRenderer:
    """Handles the visualization of a GridMap into images."""

    def __init__(
        self,
        cell_size: int = 40,
        draw_grid: bool = True,
        colors: dict | None = None
    ):
        self.cell_size = cell_size
        self.draw_grid = draw_grid

        # Allow user to override specific colors
        self.colors = {**default_colors, **(colors or {})}

    def render(self, grid: GridMap) -> np.ndarray:
        """Generate a BGR image array (NumPy) from the grid."""

        # Add 1 to dimensions so the bottom and right borders are fully visible
        img_h = grid.rows * self.cell_size + 1
        img_w = grid.cols * self.cell_size + 1
        cs = self.cell_size

        # 1. Background
        img = np.full((img_h, img_w, 3), self.colors["background"], dtype=np.uint8)

        # 2. Obstacles
        for r in range(grid.rows):
            for c in range(grid.cols):
                if grid.data[r, c] == CellType.OBSTACLE.value:
                    img[r * cs:(r + 1) * cs, c * cs:(c + 1) * cs] = self.colors["obstacle"]

        # 3. Start
        if grid.start:
            r, c = grid.start.row, grid.start.col
            img[r * cs:(r + 1) * cs, c * cs:(c + 1) * cs] = self.colors["start"]

        # 4. Ends
        for pos in grid.ends:
            r, c = pos.row, pos.col
            img[r * cs:(r + 1) * cs, c * cs:(c + 1) * cs] = self.colors["end"]

        # 5. Grid Lines
        if self.draw_grid:
            line_color = self.colors["grid_line"]
            # Horizontal lines
            for i in range(grid.rows + 1):
                cv2.line(img, (0, i * cs), (img_w - 1, i * cs), line_color, 1)
            # Vertical lines
            for i in range(grid.cols + 1):
                cv2.line(img, (i * cs, 0), (i * cs, img_h - 1), line_color, 1)

        return img

    def save(self, grid: GridMap, file_path: str | Path) -> None:
        """Render and save the grid to an image file."""
        img = self.render(grid)
        cv2.imwrite(str(file_path), img)

    def show(self, grid: GridMap, window_name: str = "GridMap") -> None:
        """Render and display the grid in an OpenCV window."""
        img = self.render(grid)
        cv2.imshow(window_name, img)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
