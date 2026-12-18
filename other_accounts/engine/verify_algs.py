from cubesim import *
ALGS = {
 # beginner method
 "sexy": ("R U R' U'", "order6"),
 "corner_insert": ("R U R' U'", "order6"),
 "second_layer_right": ("U R U' R' U' F' U F", "first"),
 "second_layer_left": ("U' L' U L U F U' F'", "first"),
 "yellow_cross": ("F R U R' U' F'", "f2l"),
 "sune": ("R U R' U R U2 R'", "f2l"),
 "corner_place": ("U R U' L' U R' U' L", "f2l"),
 "corner_twist": ("R' D' R D", "order6"),
 # 2-look OLL
 "oll_line": ("F R U R' U' F'", "f2l"),
 "oll_L": ("f R U R' U' f'", "f2l"),
 "antisune": ("R U2 R' U' R U' R'", "f2l"),
 "oll_H": ("F R U R' U' R U R' U' R U R' U' F'", "f2l"),
 "oll_pi": ("R U2 R2 U' R2 U' R2 U2 R", "f2l"),
 "oll_headlights": ("R2 D R' U2 R D' R' U2 R'", "f2l"),
 "oll_T": ("r U R' U' r' F R F'", "f2l"),
 "oll_bowtie": ("F' r U R' U' r' F R", "f2l"),
 # 2-look PLL
 "pll_Aa": ("x R' U R' D2 R U' R' D2 R2 x'", "pll"),
 "pll_T": ("R U R' U' R' F R2 U' R' U' R U R' F'", "pll"),
 "pll_Ua": ("R U' R U R U R U' R' U' R2", "pll"),
 "pll_Ub": ("R2 U R U R' U' R' U' R' U R'", "pll"),
 "pll_H": ("M2 U M2 U2 M2 U M2", "pll"),
 "pll_Z": ("M' U M2 U M2 U M' U2 M2 U'", "pll"),
 "pll_Y": ("F R U' R' U' R U R' F' R U R' U' R' F R F'", "pll"),
 "pll_Ja": ("R' U L' U2 R U' R' U2 R L", "pll"),
 "pll_Jb": ("R U R' F' R U R' U' R' F R2 U' R'", "pll"),
 # patterns
 "checkerboard": ("M2 E2 S2", "any"),
}
bad = []
for k, (a, kind) in ALGS.items():
    ok = True
    if kind == "order6": ok = order(a) == 6
    elif kind == "first": ok = keeps_first_layer(a) and not is_solved(apply(solved(), a))
    elif kind == "f2l": ok = keeps_f2l(a) and not is_solved(apply(solved(), a))
    elif kind == "pll": ok = keeps_f2l(a) and ll_top_all_same(a) and not is_solved(apply(solved(), a))
    print(("OK " if ok else "BAD"), k, "| order", order(a), "|", a)
    if not ok: bad.append(k)
s = apply(solved(), "M2 E2 S2"); print("checker F:", face_colors(s, "F"))
print("BAD:", bad)
