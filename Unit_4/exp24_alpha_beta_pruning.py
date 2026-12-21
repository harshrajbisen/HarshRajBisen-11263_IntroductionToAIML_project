# ===============================================================
# Name        : Abhay Raj
# Roll Number : 11674
# Section     : 3F
# Unit        : 4
# Experiment  : 24
# Title       : Alpha-Beta Pruning vs plain Min-Max on game trees
# ===============================================================
import math
import os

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


# ---------- Part 1: explicit game trees (nested lists, numbers are leaf utilities) ----------
def minimax_tree(node, maximizing, counter):
    counter[0] += 1
    if not isinstance(node, list):
        return node
    values = [minimax_tree(child, not maximizing, counter) for child in node]
    return max(values) if maximizing else min(values)


def alphabeta_tree(node, maximizing, alpha, beta, counter, trace, depth=0, label="root"):
    counter[0] += 1
    if not isinstance(node, list):
        return node
    value = -math.inf if maximizing else math.inf
    for i, child in enumerate(node):
        child_value = alphabeta_tree(child, not maximizing, alpha, beta, counter, trace, depth + 1, f"{label}.{i}")
        if maximizing:
            value = max(value, child_value)
            alpha = max(alpha, value)
        else:
            value = min(value, child_value)
            beta = min(beta, value)
        if beta <= alpha:
            skipped = len(node) - i - 1
            if skipped:
                trace.append(f"{'  ' * depth}PRUNE at {label}: alpha={alpha}, beta={beta} -> skipping {skipped} remaining child(ren)")
            break
    return value


# ---------- Part 2: Tic-Tac-Toe ----------
LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]


def winner(b):
    for x, y, z in LINES:
        if b[x] != " " and b[x] == b[y] == b[z]:
            return b[x]
    return None


def ttt_minimax(b, player, counter):
    counter[0] += 1
    w = winner(b)
    if w:
        return 1 if w == "X" else -1
    free = [i for i, c in enumerate(b) if c == " "]
    if not free:
        return 0
    values = []
    for m in free:
        b[m] = player
        values.append(ttt_minimax(b, "O" if player == "X" else "X", counter))
        b[m] = " "
    return max(values) if player == "X" else min(values)


def ttt_alphabeta(b, player, alpha, beta, counter):
    counter[0] += 1
    w = winner(b)
    if w:
        return 1 if w == "X" else -1
    free = [i for i, c in enumerate(b) if c == " "]
    if not free:
        return 0
    value = -math.inf if player == "X" else math.inf
    for m in free:
        b[m] = player
        child = ttt_alphabeta(b, "O" if player == "X" else "X", alpha, beta, counter)
        b[m] = " "
        if player == "X":
            value, alpha = max(value, child), max(alpha, child)
        else:
            value, beta = min(value, child), min(beta, child)
        if beta <= alpha:
            break
    return value


def main():
    out("ALPHA-BETA PRUNING vs MIN-MAX")
    out("=" * 78)
    trees = {
        "Tree A (depth 2: MAX root, three MIN nodes)": [[3, 12, 8], [2, 4, 6], [14, 5, 2]],
        "Tree B (depth 3: MAX, MIN, MAX, leaves)": [[[5, 6], [7, 4, 5]], [[3]], [[6], [6, 9]], [[7], [5], [9, 8]]],
        "Tree C (depth 4, 16 leaves)": [[[[3, 5], [6, 9]], [[1, 2], [0, -1]]], [[[7, 4], [2, 3]], [[8, 1], [5, 6]]]],
    }
    for name, tree in trees.items():
        c1, c2, trace = [0], [0], []
        v1 = minimax_tree(tree, True, c1)
        v2 = alphabeta_tree(tree, True, -math.inf, math.inf, c2, trace)
        out(name)
        out(f"  tree = {tree}")
        out(f"  Min-Max    : value = {v1}, nodes visited = {c1[0]}")
        out(f"  Alpha-Beta : value = {v2}, nodes visited = {c2[0]}  (saved {c1[0] - c2[0]} nodes, "
            f"{(c1[0] - c2[0]) / c1[0] * 100:.1f}% fewer)")
        for line in trace:
            out("    " + line)
        out(f"  Same answer from both: {v1 == v2}")
        out("-" * 78)

    out("Tic-Tac-Toe, X to move (value of the position with perfect play):")
    boards = {
        "empty board": [" "] * 9,
        "X in corner (square 1), O to move": ["X"] + [" "] * 8,
        "X: 1,5  O: 2  (X to move)": ["X", "O", " ", " ", "X", " ", " ", " ", " "],
    }
    for name, board in boards.items():
        player = "O" if board.count("X") > board.count("O") else "X"
        c1, c2 = [0], [0]
        v1 = ttt_minimax(board[:], player, c1)
        v2 = ttt_alphabeta(board[:], player, -math.inf, math.inf, c2)
        out(f"  {name:<36} value Min-Max = {v1:+d}, Alpha-Beta = {v2:+d} | nodes {c1[0]:>7,} vs {c2[0]:>6,} "
            f"({(1 - c2[0] / c1[0]) * 100:.1f}% fewer)")
    save_output("exp24_alpha_beta_output.txt")


if __name__ == "__main__":
    main()
