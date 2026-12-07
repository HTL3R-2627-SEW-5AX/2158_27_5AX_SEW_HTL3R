__author__ = "Laurin Wolf"
__date__ = "07/12/2026"
__version__ = "1.0"
__license__ = "GNU GPLv3"

import pandas as pd

def suchen(zeile, spalte, maze):
    return 0

def get_labyrinth_from_file(file_path):
    with open(file_path) as f:
        maze = [list(line.rstrip("\n")) for line in f]

    return maze



def get_start(maze):
    for y, row in enumerate(maze):
        for x, ch in enumerate(row):
            if ch == "A":
                start = (y, x)

def print_maze(maze):
    for row in maze:
        print("".join("██" if c == "#" else c * 2 for c in row))

def main() -> None:
    print("Main")
    print_maze(get_labyrinth_from_file("l1.txt"))

if __name__ == "__main__":
    main()