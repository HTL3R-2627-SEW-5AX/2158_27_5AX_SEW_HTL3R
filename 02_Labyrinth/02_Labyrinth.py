__author__ = "Laurin Wolf"
__date__ = "07/12/2026"
__version__ = "1.0"
__license__ = "GNU GPLv3"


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
    stack = [(zeile, spalte)]
    besucht = set()

    while stack:
        z, s = stack.pop()
        if (z, s) in besucht:
            continue
        besucht.add((z, s))

        if get_maze_xy(maze, z, s) == "A":
            return (z, s)          # gefunden

        for nz, ns in [(z-1, s), (z+1, s), (z, s-1), (z, s+1)]:
            if get_maze_xy(maze, nz, ns) != "#" and (nz, ns) not in besucht:
                stack.append((nz, ns))

    return None

def get_labyrinth_from_file(file_path):
    with open(file_path) as f:
        maze = [list(line.rstrip("\n")) for line in f]

    return maze

def get_maze_xy(maze, x, y):
    return maze[x][y]

def get_start(maze):
    for y, row in enumerate(maze):
        for x, ch in enumerate(row):
            if ch == "A":
                return (y, x)

def print_maze(maze):
    for row in maze:
        print("".join("██" if c == "#" else c * 2 for c in row))

def main() -> None:
    print("Main")
    print_maze(get_labyrinth_from_file("l1.txt"))
    print(suchen(1, 2, get_labyrinth_from_file("l1.txt")))

if __name__ == "__main__":
    main()