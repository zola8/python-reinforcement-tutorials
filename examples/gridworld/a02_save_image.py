# main.py
from pathlib import Path

from gridworld.cell_type import CellType
from gridworld.cell_type import Position
from gridworld.gm_image_renderer import GridMapImageRenderer
from gridworld.grid_map import GridMap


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

    renderer = GridMapImageRenderer(cell_size=40)
    image_path = Path("examples/custom_map.png")
    renderer.save(grid, image_path)
    print(f"Saved image map to {image_path.absolute()}")

    dark_mode_renderer = GridMapImageRenderer(
        cell_size=50,
        colors={"background": (50, 50, 50), "obstacle": (255, 255, 255)}
    )
    dark_mode_renderer.save(grid, "custom_map_dark.png")


if __name__ == "__main__":
    main()
