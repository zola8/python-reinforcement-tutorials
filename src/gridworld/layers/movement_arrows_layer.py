import cv2
import numpy as np

from gridworld.cell_type import Position
from gridworld.grid_map import GridMap
from gridworld.layers.base_layer import Layer


class MovementArrowsLayer(Layer):
    """Draws arrows indicating valid movement directions with padding."""

    def __init__(
        self,
        color: tuple = (0, 0, 0),
        thickness: int = 1,  # Reduced thickness for a cleaner look
        tip_length: float = 0.2,  # Tip size relative to arrow length
        padding: int = 6  # Pixels to offset from the exact centers
    ):
        self.color = color
        self.thickness = thickness
        self.tip_length = tip_length
        self.padding = padding

    def draw(self, canvas: np.ndarray, grid: GridMap, cell_size: int) -> None:
        cs = cell_size
        pad = self.padding

        for r in range(grid.rows):
            for c in range(grid.cols):
                pos = Position(r, c)

                # Skip obstacles
                if not grid.is_walkable(pos):
                    continue

                # Center of current cell
                cx = c * cs + cs // 2
                cy = r * cs + cs // 2

                # Draw arrow to each valid neighbor
                neighbors = grid.get_neighbors(pos)
                for n_pos in neighbors:
                    # Center of neighbor cell
                    nx = n_pos.col * cs + cs // 2
                    ny = n_pos.row * cs + cs // 2

                    # Calculate direction signs (-1, 0, or 1)
                    sign_x = 1 if n_pos.col > pos.col else (-1 if n_pos.col < pos.col else 0)
                    sign_y = 1 if n_pos.row > pos.row else (-1 if n_pos.row < pos.row else 0)

                    # Apply padding: move start point away from center, end point before neighbor center
                    sx = cx + sign_x * pad
                    sy = cy + sign_y * pad
                    ex = nx - sign_x * pad
                    ey = ny - sign_y * pad

                    cv2.arrowedLine(
                        canvas,
                        (int(sx), int(sy)),
                        (int(ex), int(ey)),
                        self.color,
                        self.thickness,
                        tipLength=self.tip_length
                    )
