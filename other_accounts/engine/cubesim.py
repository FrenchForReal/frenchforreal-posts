"""Tiny 3x3 cube simulator used to VERIFY every algorithm before it is published.
Model: 54 stickers (position in {-1,0,1}^3, outward normal, color). Standard WCA orientation:
U=white(top) F=green(front) R=red  L=orange  D=yellow  B=blue.
Supports: R L U D F B, wide r l u d f b, slices M E S, rotations x y z, with ' and 2.
"""
import itertools

AX = {"R": (1, 0, 0), "L": (-1, 0, 0), "U": (0, 1, 0), "D": (0, -1, 0), "F": (0, 0, 1), "B": (0, 0, -1)}
COL = {(0, 1, 0): "W", (0, -1, 0): "Y", (0, 0, 1): "G", (0, 0, -1): "B", (1, 0, 0): "R", (-1, 0, 0): "O"}

def solved():
    st = []
    for p in itertools.product((-1, 0, 1), repeat=3):
        for n, c in COL.items():
            if all(p[i] == n[i] for i in range(3) if n[i] != 0):
                st.append((p, n, c))
    return st

def rot(v, axis, q):
    """rotate integer vector v by q quarter turns CLOCKWISE seen from the tip of axis (unit vector)."""
    x, y, z = v
    for _ in range(q % 4):
        a = axis
        if a == (1, 0, 0): x, y, z = x, z, -y
        elif a == (-1, 0, 0): x, y, z = x, -z, y
        elif a == (0, 1, 0): x, y, z = -z, y, x
        elif a == (0, -1, 0): x, y, z = z, y, -x
        elif a == (0, 0, 1): x, y, z = y, -x, z
        elif a == (0, 0, -1): x, y, z = -y, x, z
    return (x, y, z)

def move_spec(tok):
    base = tok.rstrip("'2"); q = 2 if tok.endswith("2") or tok.endswith("2'") else (3 if tok.endswith("'") else 1)
    if base in AX:  # face
        a = AX[base]; return a, (lambda p, a=a: sum(p[i] * a[i] for i in range(3)) == 1), q
    if base in ("r", "l", "u", "d", "f", "b"):
        a = AX[base.upper()]; return a, (lambda p, a=a: sum(p[i] * a[i] for i in range(3)) >= 0), q
    if base == "M": return AX["L"], (lambda p: p[0] == 0), q
    if base == "E": return AX["D"], (lambda p: p[1] == 0), q
    if base == "S": return AX["F"], (lambda p: p[2] == 0), q
    if base == "x": return AX["R"], (lambda p: True), q
    if base == "y": return AX["U"], (lambda p: True), q
    if base == "z": return AX["F"], (lambda p: True), q
    raise ValueError("unknown move " + tok)

def apply(state, alg):
    for tok in alg.split():
        a, sel, q = move_spec(tok)
        state = [(rot(p, a, q), rot(n, a, q), c) if sel(p) else (p, n, c) for p, n, c in state]
    return state

def key(state): return frozenset(state)
def same(a, b): return key(a) == key(b)
def is_solved(st): return same(st, solved())

def order(alg, limit=1260):
    s = solved(); k = 0
    while True:
        s = apply(s, alg); k += 1
        if is_solved(s): return k
        if k > limit: return None

def unchanged_where(alg, cond):
    """True if every sticker whose (start) position satisfies cond is untouched by alg on a solved cube."""
    start = solved(); end = key(apply(solved(), alg))
    return all(s in end for s in start if cond(s[0]))

def keeps_f2l(alg):   # first two layers untouched (positions y<=0) -> valid last-layer alg
    return unchanged_where(alg, lambda p: p[1] <= 0)

def keeps_first_layer(alg):  # bottom layer untouched
    return unchanged_where(alg, lambda p: p[1] == -1)

def ll_top_all_same(alg):  # after alg (on solved), U face still one color -> permutation-only (PLL-like)
    st = apply(solved(), alg)
    tops = [c for p, n, c in st if n == (0, 1, 0)]
    return len(set(tops)) == 1

def inverse(alg):
    out = []
    for t in reversed(alg.split()):
        if t.endswith("2"): out.append(t)
        elif t.endswith("'"): out.append(t[:-1])
        else: out.append(t + "'")
    return " ".join(out)

def face_colors(state, face):
    """9-char string of a face as seen from outside, rows top->bottom, cols left->right (standard view)."""
    n = AX[face]
    # screen axes (right, down) for each face when viewed head-on in standard orientation
    screen = {"F": ((1, 0, 0), (0, -1, 0)), "B": ((-1, 0, 0), (0, -1, 0)), "R": ((0, 0, -1), (0, -1, 0)),
              "L": ((0, 0, 1), (0, -1, 0)), "U": ((1, 0, 0), (0, 0, 1)), "D": ((1, 0, 0), (0, 0, -1))}[face]
    cells = {}
    for p, nn, c in state:
        if nn == n:
            col = sum(p[i] * screen[0][i] for i in range(3)) + 1
            row = sum(p[i] * screen[1][i] for i in range(3)) + 1
            cells[(row, col)] = c
    return "".join(cells[(r, c)] for r in range(3) for c in range(3))

if __name__ == "__main__":
    assert order("R U R' U'") == 6
    assert order("R U R' U R U2 R'") == 6
    print("cubesim ok")
