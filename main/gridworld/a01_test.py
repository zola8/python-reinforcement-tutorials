from gridworld.cell_type import CellType
from gridworld.cell_type import Position
from gridworld.grid_map import GridMap


def main():
    grid = GridMap(rows=10, cols=10)

    grid.set_start(Position(1, 1))

    grid.add_end(Position(8, 8))
    grid.add_end(Position(0, 9))

    for r in range(3, 8):
        grid.set_cell(Position(r, 5), CellType.OBSTACLE)

    grid.set_cell(Position(2, 2), CellType.OBSTACLE)
    grid.set_cell(Position(7, 7), CellType.OBSTACLE)

    print("Generated Grid Map:")
    print("-" * 22)
    grid.print_map()
    print("-" * 22)

    print(f"Start: {grid.start}")
    print(f"Ends: {grid.ends}")
    print(f"Dimensions: {grid.rows}x{grid.cols}")


if __name__ == "__main__":
    main()
