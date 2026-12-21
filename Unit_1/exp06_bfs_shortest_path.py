# ===============================================================
# Name        : Abhay Raj
# Roll Number : 11674
# Section     : 3F
# Unit        : 1
# Experiment  : 6 (extra Python version, as per updated syllabus)
# Title       : Breadth-First Search (BFS) - shortest path in a graph
# ===============================================================
import os
from collections import deque

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
_LINES = []


def out(*parts):
    text = " ".join(str(p) for p in parts)
    print(text)
    _LINES.append(text)


def save_output(filename):
    with open(os.path.join(BASE_DIR, filename), "w", encoding="utf-8") as f:
        f.write("\n".join(_LINES) + "\n")
    print(f"[Output saved to {os.path.join(BASE_DIR, filename)}]")


# Road network from the Prolog experiment (roads work both ways)
ROADS = [("delhi", "agra"), ("agra", "gwalior"), ("gwalior", "bhopal"), ("bhopal", "jaipur"),
         ("jaipur", "ajmer"), ("delhi", "jaipur"), ("bhopal", "indore"), ("ajmer", "udaipur")]


def build_graph(edges):
    graph = {}
    for a, b in edges:
        graph.setdefault(a, []).append(b)
        graph.setdefault(b, []).append(a)
    return graph


def bfs_shortest_path(graph, start, goal):
    """Return (path, nodes_expanded). BFS explores level by level, so the first path found has fewest edges."""
    queue = deque([[start]])
    visited = {start}
    expanded = 0
    while queue:
        path = queue.popleft()
        node = path[-1]
        expanded += 1
        if node == goal:
            return path, expanded
        for neighbour in graph.get(node, []):
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(path + [neighbour])
    return None, expanded


def main():
    graph = build_graph(ROADS)
    out("Graph (adjacency list):")
    for city, neighbours in graph.items():
        out(f"  {city:<9}-> {neighbours}")
    out()
    for start, goal in [("delhi", "ajmer"), ("agra", "udaipur"), ("indore", "delhi"), ("delhi", "mumbai")]:
        path, expanded = bfs_shortest_path(graph, start, goal)
        if path:
            out(f"{start} -> {goal}: {' -> '.join(path)}  (hops = {len(path) - 1}, nodes expanded = {expanded})")
        else:
            out(f"{start} -> {goal}: no path exists (nodes expanded = {expanded})")
    save_output("exp06_bfs_output.txt")


if __name__ == "__main__":
    main()
