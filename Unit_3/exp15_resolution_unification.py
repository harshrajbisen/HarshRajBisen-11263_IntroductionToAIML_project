# ===============================================================
# Name        : Abhay Raj
# Roll Number : 11674
# Section     : 3F
# Unit        : 3
# Experiment  : 15
# Title       : Resolution Principle and Unification in First Order Logic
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


# ---- terms: variables are strings starting with '?', constants are plain strings,
# ---- compound terms / atoms are tuples (functor, arg1, arg2, ...)
def is_var(t):
    return isinstance(t, str) and t.startswith("?")


def walk(t, s):
    while is_var(t) and t in s:
        t = s[t]
    return t


def occurs(v, t, s):
    t = walk(t, s)
    if t == v:
        return True
    return isinstance(t, tuple) and any(occurs(v, a, s) for a in t[1:])


def unify(x, y, s):
    """Most general unifier (as a dict) or None."""
    if s is None:
        return None
    x, y = walk(x, s), walk(y, s)
    if x == y:
        return s
    if is_var(x):
        return None if occurs(x, y, s) else {**s, x: y}
    if is_var(y):
        return unify(y, x, s)
    if isinstance(x, tuple) and isinstance(y, tuple) and x[0] == y[0] and len(x) == len(y):
        for a, b in zip(x[1:], y[1:]):
            s = unify(a, b, s)
            if s is None:
                return None
        return s
    return None


def subst(t, s):
    t = walk(t, s)
    if isinstance(t, tuple):
        return (t[0],) + tuple(subst(a, s) for a in t[1:])
    return t


def show_term(t):
    if isinstance(t, tuple):
        return f"{t[0]}({', '.join(show_term(a) for a in t[1:])})"
    return t


def show_clause(clause):
    if not clause:
        return "[] (empty clause)"
    return " | ".join(sorted(("~" if neg else "") + show_term(atom) for neg, atom in clause))


def show_subst(s):
    return "{" + ", ".join(f"{k} -> {show_term(subst(v, s))}" for k, v in sorted(s.items())) + "}" if s is not None else "FAIL"


# ---- clauses: frozenset of literals (is_negated, atom)
def rename(clause, tag):
    def r(t):
        if is_var(t):
            return t + tag
        if isinstance(t, tuple):
            return (t[0],) + tuple(r(a) for a in t[1:])
        return t
    return frozenset((neg, r(atom)) for neg, atom in clause)


def normalize(clause):
    mapping = {}

    def r(t):
        if is_var(t):
            mapping.setdefault(t, f"?{len(mapping) + 1}")
            return mapping[t]
        if isinstance(t, tuple):
            return (t[0],) + tuple(r(a) for a in t[1:])
        return t
    return frozenset((neg, r(atom)) for neg, atom in sorted(clause, key=lambda l: (str(l[1]), l[0])))


def resolvents(c1, c2):
    c2 = rename(c2, "_r")
    for l1 in c1:
        for l2 in c2:
            if l1[0] != l2[0]:
                s = unify(l1[1], l2[1], {})
                if s is not None:
                    merged = (c1 - {l1}) | (c2 - {l2})
                    new = frozenset((neg, subst(atom, s)) for neg, atom in merged)
                    yield normalize(new), s


def is_tautology(clause):
    return any((not neg, atom) in clause for neg, atom in clause)


def resolution_refutation(clauses, limit=400):
    clauses = [normalize(c) for c in clauses]
    parents = {c: None for c in clauses}
    i = 0
    while i < len(clauses):
        for j in range(i):
            for res, s in resolvents(clauses[i], clauses[j]):
                if res in parents or is_tautology(res):
                    continue
                parents[res] = (clauses[i], clauses[j], s)
                clauses.append(res)
                if not res:
                    return True, clauses, parents
                if len(clauses) > limit:
                    return False, clauses, parents
        i += 1
    return False, clauses, parents


def print_proof(parents, clause, done, depth=0):
    if clause in done:
        return
    done.add(clause)
    info = parents[clause]
    if info:
        print_proof(parents, info[0], done)
        print_proof(parents, info[1], done)
    label = "given" if info is None else f"resolve [{show_clause(info[0])}] with [{show_clause(info[1])}] using {show_subst(info[2])}"
    out(f"  {show_clause(clause):<48} <- {label}")


def L(neg, pred, *args):
    return (neg, (pred,) + tuple(args))


def prove(title, knowledge_base, goal_atom):
    out(f"THEOREM: {title}")
    out("Knowledge base (clausal form):")
    for c in knowledge_base:
        out("  " + show_clause(frozenset(c)))
    negated_goal = frozenset([(True, goal_atom)])
    out("Negated goal added : " + show_clause(negated_goal))
    proved, clauses, parents = resolution_refutation([frozenset(c) for c in knowledge_base] + [negated_goal])
    if proved:
        out("Proof trace:")
        print_proof(parents, frozenset(), set())
        out("RESULT: empty clause derived -> the theorem is PROVED.")
    else:
        out(f"No empty clause after generating {len(clauses)} clauses -> the theorem CANNOT be proved from this knowledge base.")
    out("-" * 90)


def main():
    out("PART 1: UNIFICATION")
    out("=" * 90)
    tests = [
        (("Knows", "John", "?x"), ("Knows", "John", "Jane")),
        (("Knows", "John", "?x"), ("Knows", "?y", "?z")),
        (("Knows", "John", "?x"), ("Knows", "?y", ("Mother", "?y"))),
        (("Knows", "?x", "?x"), ("Knows", "John", "Jane")),
        (("P", "?x", ("f", "?x")), ("P", "?y", "?y")),
        (("Loves", "?x", "?y"), ("Hates", "?x", "?y")),
    ]
    for a, b in tests:
        out(f"unify({show_term(a)}, {show_term(b)}) = {show_subst(unify(a, b, {}))}")
    out()
    out("PART 2: RESOLUTION REFUTATION")
    out("=" * 90)
    prove("All humans are mortal; Socrates is human  |=  Mortal(Socrates)",
          [[L(True, "Human", "?x"), L(False, "Mortal", "?x")],
           [L(False, "Human", "Socrates")]],
          ("Mortal", "Socrates"))
    prove("Parents of parents are grandparents  |=  Grandparent(Tom, Ann)",
          [[L(True, "Parent", "?x", "?y"), L(True, "Parent", "?y", "?z"), L(False, "Grandparent", "?x", "?z")],
           [L(False, "Parent", "Tom", "Bob")],
           [L(False, "Parent", "Bob", "Ann")]],
          ("Grandparent", "Tom", "Ann"))
    prove("Greeks are human, humans are mortal, Zeus is Greek  |=  Mortal(Zeus)",
          [[L(True, "Greek", "?x"), L(False, "Human", "?x")],
           [L(True, "Human", "?x"), L(False, "Mortal", "?x")],
           [L(False, "Greek", "Zeus")]],
          ("Mortal", "Zeus"))
    prove("Same knowledge base, but goal Mortal(Plato) (nothing is known about Plato)",
          [[L(True, "Human", "?x"), L(False, "Mortal", "?x")],
           [L(False, "Human", "Socrates")]],
          ("Mortal", "Plato"))
    save_output("exp15_resolution_output.txt")


if __name__ == "__main__":
    main()
