__author__ = "Laurin Wolf"
__date__ = "07/12/2026"
__version__ = "1.0"
__license__ = "GNU GPLv3"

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

def alle_suchen(zeile, spalte, maze, print = False):
    if get_maze_xy(maze, zeile, spalte) == 'A':
        print_labyrinth(maze)
        return True
    elif (get_maze_xy(maze, zeile, spalte) == '#') or (get_maze_xy(maze, zeile, spalte) == '.'):
        return False
    set_maze_xy(maze, zeile, spalte, '.')
    count = (alle_suchen(zeile - 1, spalte, maze)      # oben
            + alle_suchen(zeile, spalte + 1, maze)   # rechts
            + alle_suchen(zeile + 1, spalte, maze)   # unten
            + alle_suchen(zeile, spalte - 1, maze))  # links
    set_maze_xy(maze, zeile, spalte, ' ')
    return count

def get_labyrinth_from_file(file_path):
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
    labyrinth = from_strings(maps[2])
    print(alle_suchen(1, 5, labyrinth, True))
if __name__ == "__main__":
    main()