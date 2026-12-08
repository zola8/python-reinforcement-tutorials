from pathlib import Path

from gridworld.cell_type import CellType
from gridworld.cell_type import Position
from gridworld.grid_map import GridMap


def main():
    # 1. Create a 10x10 grid
    grid = GridMap(rows=10, cols=10)

    # 2. Set Start Point
    grid.set_start(Position(1, 1))

    # 3. Set Two End Points
    grid.add_end(Position(8, 8))
    grid.add_end(Position(1, 8))

    # 4. Add Obstacles (Blocks)

    # A. Create a border around the map
    for r in range(10):
        for c in range(10):
            if r == 0 or r == 9 or c == 0 or c == 9:
                grid.set_cell(Position(r, c), CellType.OBSTACLE)

    # B. Add some blocks in the middle
    # A vertical wall segment
    for r in range(3, 7):
        grid.set_cell(Position(r, 4), CellType.OBSTACLE)

    # A horizontal block
    for c in range(6, 9):
        grid.set_cell(Position(5, c), CellType.OBSTACLE)

    # A single isolated block
    grid.set_cell(Position(2, 7), CellType.OBSTACLE)

    # 5. Save to file
    map_file = Path("../../src/gridworld/data/custom_map.txt")
    grid.save_to_file(map_file)
    print(f"Map saved to {map_file.absolute()}")

    # 6. Print the map
    print("\nGenerated Map:")
    print("-" * 12)
    grid.print_map()
    print("-" * 12)
    print(f"Start: {grid.start}")
    print(f"Ends: {grid.ends}")


if __name__ == "__main__":
    main()
