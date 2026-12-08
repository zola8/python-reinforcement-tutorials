from abc import ABC
from abc import abstractmethod

import numpy as np

from gridworld.grid_map import GridMap


class Layer(ABC):
    """Base class for all visual layers."""

    @abstractmethod
    def draw(self, canvas: np.ndarray, grid: GridMap, cell_size: int) -> None:
        """Draws directly onto the canvas in-place."""
        pass
