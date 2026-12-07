__author__ = "Laurin Wolf"
__date__ = "07/12/2026"
__version__ = "1.0"
__license__ = "GNU GPLv3"

import argparse
import time

maps = [
    [
        "############",
        "#  #     # #",
        "## # ### # #",
        "#  # # # # #",
        "## ### # # #",
        "#        # #",
        "## ####### #",
        "#          #",
        "# ######## #",
        "# #   #    #",
        "#   #   # ##",
        "######A#####",
    ],
    [
        "################################",
        "#                              #",
        "# ############################ #",
        "# # ###       ##  #          # #",
        "# #     ##### ### # ########## #",
        "# #   ##### #     # #      ### #",
        "# # ##### #   ###   # # ## # # #",
        "# # ### # ## ######## # ##   # #",
        "# ##### #  # #   #    #    ### #",
        "# # ### ## # # # # ####### # # #",
        "# #        # #   #     #     # #",
        "# ######## # ######### # ### # #",
        "# ####     #  # #   #  # ##### #",
        "# # #### #### # # # # ## # ### #",
        "#                      # #     #",
        "###########################A####",
    ],
    [
        "###########################A####",
        "#   #      ## # # ###  #     # #",
        "# ###### #### # # #### ##### # #",
        "# # ###  ## # # # #          # #",
        "# # ### ### # # # # # #### # # #",
        "# #     ### # # # # # ## # # # #",
        "# # # # ### # # # # ######## # #",
        "# # # #     #          #     # #",
        "# ### ################ # # # # #",
        "# #   #             ## # #   # #",
        "# # #### ############# # #   # #",
        "# #                    #     # #",
        "# # #################### # # # #",
        "# # #### #           ###     # #",
        "# # ## # ### ### ### ### # ### #",
        "# #    #     ##  ##  # ###   # #",
        "# ####   ###### #### # ###  ## #",
        "###########################A####",
    ],
    [
        "#############",
        "#           #",
        "#           #",
        "#           #",
        "###########A#",
    ],
]


def from_strings(map):
    """Wandelt die Strings in eine Liste von Listen von Zeichen um."""
    return [list(zeile) for zeile in map]

def suchen(zeile, spalte, maze):
    if get_maze_xy(maze, zeile, spalte) == 'A':
        return True
    elif (get_maze_xy(maze, zeile, spalte) == '#') or (get_maze_xy(maze, zeile, spalte) == '.'):
        return False
    set_maze_xy(maze, zeile, spalte, '.')
    print_labyrinth(maze)
    time.sleep(0.1)
    return (suchen(zeile - 1, spalte, maze)      # oben
            or suchen(zeile, spalte + 1, maze)   # rechts
            or suchen(zeile + 1, spalte, maze)   # unten
            or suchen(zeile, spalte - 1, maze))  # links

    return None

def alle_suchen(zeile, spalte, maze, print = False, delay = 0):
    if get_maze_xy(maze, zeile, spalte) == 'A':
        if print: print_labyrinth(maze)
        return True
    elif (get_maze_xy(maze, zeile, spalte) == '#') or (get_maze_xy(maze, zeile, spalte) == '.'):
        return False
    set_maze_xy(maze, zeile, spalte, '.')
    time.sleep(delay / 1000)
    count = (alle_suchen(zeile - 1, spalte, maze, print, delay)    # oben
             + alle_suchen(zeile, spalte + 1, maze, print, delay)  # rechts
             + alle_suchen(zeile + 1, spalte, maze, print, delay)  # unten
             + alle_suchen(zeile, spalte - 1, maze, print, delay)) # links
    set_maze_xy(maze, zeile, spalte, ' ')
    return count

def lade_labyrinth(file_path):
    with open(file_path) as f:
        maze = [list(line.rstrip("\n")) for line in f]

    return maze

def get_maze_xy(maze, x, y):
    return maze[x][y]

def set_maze_xy(maze, x, y, s):
    maze[x][y] = s

def get_start(maze):
    for y, row in enumerate(maze):
        for x, ch in enumerate(row):
            if ch == "A":
                return (y, x)

def print_labyrinth(maze):
    for row in maze:
        print("".join("██" if c == "#" else c * 2 for c in row))

def main() -> None:
    """labyrinth = from_strings(maps[2])
    print_labyrinth(labyrinth)
    suchen(1, 5, labyrinth)


    labyrinth = from_strings(maps[1])
    print_labyrinth(labyrinth)
    suchen(1, 5, labyrinth)
"""
    parser = argparse.ArgumentParser(
        description="Maze solver made by Laurin Wolf"
    )

    parser.add_argument("filename", help="file containing the labyrinth")


    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        dest="verbose",
        help="Ausführliche Ausgabe aktivieren",
    )

    parser.add_argument(
        "-x",
        "--xstart",
        dest="x",
        help="Start-Spalte",
        type=int
    )

    parser.add_argument(
        "-y",
        "--ystart",
        dest="y",
        help="Start-Zeile",
        type=int
    )

    parser.add_argument(
        "-p",
        "--print",
        action="store_true",
        dest="print",
        help="jede Lösung ausgeben",
    )

    parser.add_argument(
        "-t",
        "--time",
        action="store_true",
        dest="time",
        help="Laufzeit ausgeben",
        default=False,
    )

    parser.add_argument(
        "-d",
        "--delay",
        dest="delay",
        help="Pause zwischen den Schritten in Millisekunden",
        type=int,
        default=0
    )

    args = parser.parse_args()

    labyrinth = lade_labyrinth(args.filename)

    start = time.perf_counter()
    anzahl = alle_suchen(args.y, args.x, labyrinth, args.print, args.delay)
    dauer = time.perf_counter() - start

    print("Anzahl Wege:", anzahl)
    if args.time:
        print(f"Total calculation time: {dauer:.4f}s")


if __name__ == "__main__":
    main()