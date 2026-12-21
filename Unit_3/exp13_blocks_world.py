# ===============================================================
# Name        : Abhay Raj
# Roll Number : 11674
# Section     : 3F
# Unit        : 3
# Experiment  : 13
# Title       : Blocks World - state validity (on, clear, on_table) and planning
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


# A state maps each block to what it rests on: another block or "table".
def on(state, x, y):
    return state.get(x) == y


def on_table(state, x):
    return state.get(x) == "table"


def clear(state, x):
    return x not in state.values()


def facts(state):
    lines = [f"on({b},{s})" for b, s in sorted(state.items()) if s != "table"]
    lines += [f"on_table({b})" for b in sorted(state) if on_table(state, b)]
    lines += [f"clear({b})" for b in sorted(state) if clear(state, b)]
    return ", ".join(lines)


def validate(state):
    """Return (is_valid, list_of_problems)."""
    problems = []
    for block, support in state.items():
        if support == block:
            problems.append(f"{block} cannot be on itself")
        elif support != "table" and support not in state:
            problems.append(f"{block} is on unknown object '{support}'")
    holders = {}
    for block, support in state.items():
        if support != "table":
            holders.setdefault(support, []).append(block)
    for support, blocks in sorted(holders.items()):
        if len(blocks) > 1:
            problems.append(f"{' and '.join(sorted(blocks))} are both on {support} (only one block fits on top)")
    for block in sorted(state):
        seen, current = set(), block
        while current != "table" and current in state:
            if current in seen:
                msg = f"circular stacking involving {block}"
                if msg not in problems:
                    problems.append(msg)
                break
            seen.add(current)
            current = state[current]
    return (not problems), problems


def move(state, block, destination):
    """Move `block` onto `destination` (a block or 'table'). Raises ValueError if illegal."""
    if block not in state:
        raise ValueError(f"unknown block {block}")
    if not clear(state, block):
        raise ValueError(f"{block} is not clear (something is on top of it)")
    if destination != "table":
        if destination not in state:
            raise ValueError(f"unknown destination {destination}")
        if destination == block:
            raise ValueError("a block cannot be placed on itself")
        if not clear(state, destination):
            raise ValueError(f"{destination} is not clear")
    if state[block] == destination:
        raise ValueError(f"{block} is already on {destination}")
    new_state = dict(state)
    new_state[block] = destination
    return new_state


def plan(start, goal):
    """Breadth-first search for the shortest sequence of legal moves."""
    key = lambda s: tuple(sorted(s.items()))
    queue, seen = deque([(start, [])]), {key(start)}
    while queue:
        state, steps = queue.popleft()
        if key(state) == key(goal):
            return steps
        for block in state:
            for dest in list(state) + ["table"]:
                try:
                    nxt = move(state, block, dest)
                except ValueError:
                    continue
                if key(nxt) not in seen:
                    seen.add(key(nxt))
                    queue.append((nxt, steps + [(block, dest)]))
    return None


def draw(state):
    """Draw stacks as columns (bottom to top)."""
    bases = [b for b in sorted(state) if on_table(state, b)]
    stacks = []
    for base in bases:
        stack, current = [base], base
        while True:
            above = [b for b, s in state.items() if s == current]
            if not above:
                break
            current = above[0]
            stack.append(current)
        stacks.append(stack)
    height = max(len(s) for s in stacks)
    rows = []
    for level in range(height - 1, -1, -1):
        rows.append("  " + "  ".join(s[level] if level < len(s) else " " for s in stacks))
    rows.append("  " + "--".join("-" for _ in stacks) + "  (table)")
    return "\n".join(rows)


def main():
    out("BLOCKS WORLD")
    out("=" * 60)
    states = {
        "S1 (valid: A on B, B and C on table)": {"A": "B", "B": "table", "C": "table"},
        "S2 (valid tower C on B on A)": {"A": "table", "B": "A", "C": "B"},
        "S3 (invalid: A and C both on B)": {"A": "B", "C": "B", "B": "table"},
        "S4 (invalid: A on B and B on A)": {"A": "B", "B": "A", "C": "table"},
        "S5 (invalid: A on unknown block Z)": {"A": "Z", "B": "table"},
    }
    for name, state in states.items():
        ok, problems = validate(state)
        out(f"{name}\n  facts : {facts(state)}\n  valid : {ok}")
        for p in problems:
            out(f"  problem: {p}")
        out()

    out("Legal / illegal moves from S2 (tower C on B on A):")
    s2 = states["S2 (valid tower C on B on A)"]
    for block, dest in [("C", "table"), ("B", "table"), ("A", "C"), ("C", "C")]:
        try:
            result = move(s2, block, dest)
            out(f"  move({block},{dest}) -> OK  : {facts(result)}")
        except ValueError as err:
            out(f"  move({block},{dest}) -> ILLEGAL: {err}")

    out()
    start = {"C": "A", "A": "table", "B": "table"}
    goal = {"A": "B", "B": "C", "C": "table"}
    out("Planning: start state")
    out(draw(start))
    out("goal state")
    out(draw(goal))
    steps = plan(start, goal)
    out(f"Shortest plan ({len(steps)} moves):")
    state = start
    for i, (block, dest) in enumerate(steps, 1):
        state = move(state, block, dest)
        out(f"  {i}. move {block} onto {dest}")
        out(draw(state))
    save_output("exp13_blocks_world_output.txt")


if __name__ == "__main__":
    main()
