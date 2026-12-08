import cv2
import numpy as np

from gridworld.grid_map import GridMap
from gridworld.layers.base_layer import Layer


class GridLinesLayer(Layer):
    """Draws the grid borders. Intended to be the top-most layer."""

    def __init__(self, color: tuple = (200, 200, 200), thickness: int = 1):
        self.color = color
        self.thickness = thickness

    def draw(self, canvas: np.ndarray, grid: GridMap, cell_size: int) -> None:
        img_h, img_w = canvas.shape[:2]

        # Horizontal lines
        for i in range(grid.rows + 1):
            y = i * cell_size
            cv2.line(canvas, (0, y), (img_w - 1, y), self.color, self.thickness)

        # Vertical lines
        for i in range(grid.cols + 1):
            x = i * cell_size
            cv2.line(canvas, (x, 0), (x, img_h - 1), self.color, self.thickness)
