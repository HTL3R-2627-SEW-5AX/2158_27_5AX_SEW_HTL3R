__author__ = "Laurin Wolf"
__date__ = "07/12/2026"
__version__ = "1.0"
__license__ = "GNU GPLv3"

import heapq
import time
from collections import deque

LAB = [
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
]


# ---------------------------------------------------------------------------
# Hilfsfunktionen
# ---------------------------------------------------------------------------

def nachbarn(labyrinth, pos):
    """Alle begehbaren Nachbarfelder: oben, rechts, unten, links."""
    z, s = pos
    for nz, ns in [(z - 1, s), (z, s + 1), (z + 1, s), (z, s - 1)]:
        if 0 <= nz < len(labyrinth) and 0 <= ns < len(labyrinth[nz]):
            if labyrinth[nz][ns] != "#":
                yield (nz, ns)


def ist_ausgang(labyrinth, pos):
    z, s = pos
    return labyrinth[z][s] == "A"


def ausgaenge(labyrinth):
    """Positionen aller 'A' (ein Labyrinth kann mehrere Ausgaenge haben)."""
    return [(z, s) for z, zeile in enumerate(labyrinth)
            for s, ch in enumerate(zeile) if ch == "A"]


def weg_zurueckverfolgen(vorgaenger, ziel):
    """Baut den Weg vom Start zum Ziel aus dem Vorgaenger-Dictionary."""
    weg = [ziel]
    while vorgaenger[weg[-1]] is not None:
        weg.append(vorgaenger[weg[-1]])
    weg.reverse()
    return weg


def print_weg(labyrinth, weg):
    feld = [list(zeile) for zeile in labyrinth]
    for z, s in weg:
        if feld[z][s] == " ":
            feld[z][s] = "."
    for zeile in feld:
        print("".join("██" if c == "#" else c * 2 for c in zeile))


# ---------------------------------------------------------------------------
# Bonus 1: Breitensuche (BFS)
# ---------------------------------------------------------------------------

def breitensuche(labyrinth, start):
    """
    Findet den KUERZESTEN Weg vom Start zu einem Ausgang.

    Idee: eine Queue (FIFO). Felder werden in der Reihenfolge ihrer
    Entfernung vom Start untersucht. Das erste Mal, dass wir ein 'A'
    erreichen, ist deshalb automatisch der kuerzeste Weg.

    Rueckgabe: (weg, statistik) - weg ist eine Liste von Positionen
    oder [] wenn es keinen Ausgang gibt.
    """
    queue = deque([start])
    vorgaenger = {start: None}   # merkt sich: von wo kam ich auf dieses Feld?
    untersucht = 0               # wie viele Felder aus der Queue genommen
    max_queue = 1                # groesste Queue-Laenge ~ Speicherbedarf

    while queue:
        pos = queue.popleft()    # popleft = FIFO -> Breitensuche
        untersucht += 1

        if ist_ausgang(labyrinth, pos):
            weg = weg_zurueckverfolgen(vorgaenger, pos)
            return weg, {"untersucht": untersucht, "max_speicher": max_queue}

        for nachbar in nachbarn(labyrinth, pos):
            if nachbar not in vorgaenger:      # noch nie gesehen
                vorgaenger[nachbar] = pos
                queue.append(nachbar)

        max_queue = max(max_queue, len(queue))

    return [], {"untersucht": untersucht, "max_speicher": max_queue}


# ---------------------------------------------------------------------------
# Bonus 2: A*-Suche
# ---------------------------------------------------------------------------

def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def a_stern(labyrinth, start):
    """
    Findet ebenfalls den kuerzesten Weg, untersucht aber meist weniger Felder.

    Jedes Feld bekommt eine Prioritaet f = g + h
      g = bisher zurueckgelegte Schritte vom Start
      h = geschaetzte Restdistanz (Manhattan-Abstand zum naechsten Ausgang)

    Die Priority Queue (heapq) liefert immer das Feld mit dem kleinsten f.
    Weil der Manhattan-Abstand die echte Distanz nie ueberschaetzt,
    ist der gefundene Weg garantiert der kuerzeste.
    """
    ziele = ausgaenge(labyrinth)

    def h(pos):
        return min(manhattan(pos, ziel) for ziel in ziele)

    heap = [(h(start), 0, start)]   # (f, g, position)
    vorgaenger = {start: None}
    bester_g = {start: 0}           # kuerzeste bekannte Distanz zu jedem Feld
    untersucht = 0
    max_heap = 1

    while heap:
        f, g, pos = heapq.heappop(heap)

        if g > bester_g[pos]:       # veralteter Eintrag, es gibt schon einen kuerzeren Weg
            continue
        untersucht += 1

        if ist_ausgang(labyrinth, pos):
            weg = weg_zurueckverfolgen(vorgaenger, pos)
            return weg, {"untersucht": untersucht, "max_speicher": max_heap}

        for nachbar in nachbarn(labyrinth, pos):
            neues_g = g + 1
            if nachbar not in bester_g or neues_g < bester_g[nachbar]:
                bester_g[nachbar] = neues_g
                vorgaenger[nachbar] = pos
                heapq.heappush(heap, (neues_g + h(nachbar), neues_g, nachbar))

        max_heap = max(max_heap, len(heap))

    return [], {"untersucht": untersucht, "max_speicher": max_heap}


# ---------------------------------------------------------------------------
# Zum Vergleich: Tiefensuche, die den gefundenen Weg zurueckgibt
# ---------------------------------------------------------------------------

def tiefensuche(labyrinth, start):
    """Iterative Tiefensuche mit Stack (entspricht deinem rekursiven suchen)."""
    stack = [start]
    vorgaenger = {start: None}
    untersucht = 0
    max_stack = 1

    while stack:
        pos = stack.pop()        # pop = LIFO -> Tiefensuche
        untersucht += 1

        if ist_ausgang(labyrinth, pos):
            weg = weg_zurueckverfolgen(vorgaenger, pos)
            return weg, {"untersucht": untersucht, "max_speicher": max_stack}

        for nachbar in nachbarn(labyrinth, pos):
            if nachbar not in vorgaenger:
                vorgaenger[nachbar] = pos
                stack.append(nachbar)

        max_stack = max(max_stack, len(stack))

    return [], {"untersucht": untersucht, "max_speicher": max_stack}


# ---------------------------------------------------------------------------
# Vergleich
# ---------------------------------------------------------------------------

def vergleichen(labyrinth, start):
    print(f"{'Verfahren':<14}{'Weglaenge':>10}{'untersucht':>12}{'max. Speicher':>15}{'Zeit [ms]':>11}")
    for name, verfahren in [("Tiefensuche", tiefensuche),
                            ("Breitensuche", breitensuche),
                            ("A*", a_stern)]:
        t0 = time.perf_counter()
        weg, stat = verfahren(labyrinth, start)
        ms = (time.perf_counter() - t0) * 1000
        laenge = len(weg) - 1 if weg else "-"
        print(f"{name:<14}{laenge:>10}{stat['untersucht']:>12}{stat['max_speicher']:>15}{ms:>11.3f}")


def main():
    start = (5, 5)
    weg, _ = breitensuche(LAB, start)
    print("Kuerzester Weg (BFS):")
    print_weg(LAB, weg)
    print()
    vergleichen(LAB, start)


if __name__ == "__main__":
    main()