from pathlib import Path

from gridworld.cell_type import CellType
from gridworld.cell_type import Position
from gridworld.grid_map import GridMap
from gridworld.image_renderer import GridMapRenderer
from gridworld.layers.movement_arrows_layer import MovementArrowsLayer


def main():
    grid = GridMap(rows=10, cols=10)
    grid.set_start(Position(1, 1))
    grid.add_end(Position(8, 8))
    grid.add_end(Position(1, 8))

    for r in range(10):
        for c in range(10):
            if r == 0 or r == 9 or c == 0 or c == 9:
                grid.set_cell(Position(r, c), CellType.OBSTACLE)
    for r in range(3, 7):
        grid.set_cell(Position(r, 4), CellType.OBSTACLE)

    renderer = GridMapRenderer(cell_size=40)
    renderer.save(grid, Path("map_basic.png"))
    print("Saved map_basic.png")

    renderer.add_layer(MovementArrowsLayer())
    renderer.save(grid, Path("generated/map_with_arrows.png"))
    print("Saved map_with_arrows.png")


if __name__ == "__main__":
    main()
