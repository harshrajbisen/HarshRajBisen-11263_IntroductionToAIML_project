# ===============================================================
# Name        : Abhay Raj
# Roll Number : 11674
# Section     : 3F
# Unit        : 2
# Experiment  : 12
# Title       : N-Queens problem using backtracking (CSP)
# ===============================================================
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


def solve_n_queens(n):
    """Variables: one queen per row. Domain: columns 0..n-1.
    Constraints: no two queens share a column or a diagonal. Returns (solutions, backtracks)."""
    solutions, columns, stats = [], [], {"backtracks": 0}

    def is_safe(row, col):
        return all(c != col and abs(c - col) != row - r for r, c in enumerate(columns))

    def place(row):
        if row == n:
            solutions.append(tuple(columns))
            return
        placed_any = False
        for col in range(n):
            if is_safe(row, col):
                placed_any = True
                columns.append(col)
                place(row + 1)
                columns.pop()
        if not placed_any:
            stats["backtracks"] += 1      # dead end: no column works in this row

    place(0)
    return solutions, stats["backtracks"]


def board_text(solution):
    n = len(solution)
    return "\n".join("  " + " ".join("Q" if col == c else "." for c in range(n)) for col in solution)


def main():
    out("N-Queens using backtracking")
    out("=" * 50)
    out(f"{'N':<4}{'Solutions':>12}{'Dead ends':>14}")
    results = {}
    for n in range(1, 9):
        sols, dead = solve_n_queens(n)
        results[n] = sols
        out(f"{n:<4}{len(sols):>12}{dead:>14}")
    out()
    out("All solutions for N = 4:")
    for i, sol in enumerate(results[4], 1):
        out(f"Solution {i}: columns per row = {sol}")
        out(board_text(sol))
    out()
    out("First solution for N = 8:")
    out(f"Columns per row = {results[8][0]}")
    out(board_text(results[8][0]))
    out()
    out("N = 2 and N = 3 have no solution:", len(results[2]) == 0 and len(results[3]) == 0)
    save_output("exp12_n_queens_output.txt")


if __name__ == "__main__":
    main()
