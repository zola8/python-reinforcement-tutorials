# gridworld/renderer.py
from pathlib import Path

import cv2
import numpy as np

from .grid_map import GridMap
from .layers.base_layer import Layer
from .layers.gridlines_layer import GridLinesLayer
from .layers.terrain_layer import TerrainLayer


class GridMapRenderer:
    """Composites multiple layers to render a GridMap into an image."""

    def __init__(self, cell_size: int = 40):
        self.cell_size = cell_size

        # Default layer stack
        self.layers: list[Layer] = [
            TerrainLayer(),
            GridLinesLayer()  # Grid lines are last
        ]

    def add_layer(self, layer: Layer, index: int | None = None) -> None:
        """
        Add a layer to the rendering stack.
        If index is None, inserts the layer just before the last layer 
        (assuming the last layer is an overlay like GridLines).
        """
        if index is None:
            self.layers.insert(-1, layer)
        else:
            self.layers.insert(index, layer)

    def render(self, grid: GridMap) -> np.ndarray:
        """Generate a BGR image array (NumPy) from the grid."""
        # Add 1 to dimensions so the bottom and right borders are fully visible
        img_h = grid.rows * self.cell_size + 1
        img_w = grid.cols * self.cell_size + 1

        # Create blank BGR canvas
        canvas = np.full((img_h, img_w, 3), 255, dtype=np.uint8)

        # Execute each layer in order
        for layer in self.layers:
            layer.draw(canvas, grid, self.cell_size)

        return canvas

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
