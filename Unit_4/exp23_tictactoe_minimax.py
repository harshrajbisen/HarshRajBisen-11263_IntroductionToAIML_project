# ===============================================================
# Name        : Abhay Raj
# Roll Number : 11674
# Section     : 3F
# Unit        : 4
# Experiment  : 23
# Title       : 3x3 Tic-Tac-Toe agent using Min-Max (adversarial search)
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


LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]
nodes = 0


def winner(board):
    for a, b, c in LINES:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return None


def moves(board):
    return [i for i, cell in enumerate(board) if cell == " "]


def minimax(board, player, ai):
    """Utility from the AI's point of view: +1 AI wins, -1 AI loses, 0 draw."""
    global nodes
    nodes += 1
    w = winner(board)
    if w:
        return 1 if w == ai else -1
    free = moves(board)
    if not free:
        return 0
    opponent = "O" if player == "X" else "X"
    scores = []
    for m in free:
        board[m] = player
        scores.append(minimax(board, opponent, ai))
        board[m] = " "
    return max(scores) if player == ai else min(scores)


def best_move(board, player):
    global nodes
    nodes = 0
    opponent = "O" if player == "X" else "X"
    best, best_score, evaluated = None, -2, {}
    for m in moves(board):
        board[m] = player
        score = minimax(board, opponent, player)
        board[m] = " "
        evaluated[m] = score
        if score > best_score:
            best, best_score = m, score
    return best, best_score, evaluated, nodes


def show(board):
    rows = [" " + " | ".join(board[r * 3:r * 3 + 3]) for r in range(3)]
    return ("\n" + "---+---+---\n").join(rows)


def play(x_strategy, o_strategy, title):
    out(title)
    board, player, total_nodes = [" "] * 9, "X", 0
    while not winner(board) and moves(board):
        strategy = x_strategy if player == "X" else o_strategy
        if strategy == "minimax":
            move, score, _, n = best_move(board, player)
            total_nodes += n
            note = f"(minimax score {score:+d}, {n} nodes searched)"
        else:
            move, note = moves(board)[0], "(naive: first free square)"
        board[move] = player
        out(f"{player} plays square {move + 1} {note}")
        player = "O" if player == "X" else "X"
    out(show(board))
    w = winner(board)
    out(f"RESULT: {w + ' wins' if w else 'Draw'}   | total nodes searched by minimax: {total_nodes}")
    out("=" * 60)


def main():
    out("TIC-TAC-TOE WITH MIN-MAX (squares numbered 1-9, row by row)")
    out("=" * 60)
    board = ["X", "O", "X", " ", "O", " ", " ", " ", " "]
    out("Position analysis, X to move:")
    out(show(board))
    move, score, evaluated, n = best_move(board, "X")
    for m, s in evaluated.items():
        out(f"  square {m + 1}: minimax value {s:+d}")
    out(f"Best move for X: square {move + 1} (value {score:+d}, {n} nodes searched)")
    out("=" * 60)
    play("minimax", "minimax", "Game 1: Min-Max (X) vs Min-Max (O)  -> perfect play")
    play("minimax", "naive", "Game 2: Min-Max (X) vs naive player (O)")
    save_output("exp23_tictactoe_output.txt")


if __name__ == "__main__":
    main()
