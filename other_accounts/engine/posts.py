import sys
sys.path.insert(0, "/home/claude/brand2")
from engine2 import *

N = 6

# =================== SOLVE THE CUBE — post 1: notation ===================
def cube_post(key):
    t = THEMES[key]; h = "solvethecube.daily"; out = []
    hand = font("hand", 52, 700)

    # 1 cover
    c = canvas(t)
    kicker(c, t, 150, "Cube basics · 01")
    y = title(c, t, 225, "Can't read cube\nalgorithms?", 96)
    cube = iso_cube(400, "WWWWWWWWW", "BBRBBRBBO", "RRGRRYRRW")
    place(c, shadowed(cube, (10, 14), 14, 110), W // 2, 735)
    pillbox(c, W // 2, 1080, "R  U  R'  U'", t["accent"], INK, 64, 900)
    T(c, (W // 2, 1158), "Learn cube notation in 60 seconds", font("sans", 36, 600), t["sub"], "ma")
    sticker(c, "🤯", 905, 560, 110, -12)
    footer(c, t, 0, N, h); out.append(c)

    # 2 one letter = one face
    c = canvas(t)
    kicker(c, t, 150, "Rule 1")
    title(c, t, 215, "Each letter = one face", 76)
    cx, cy, sz = W // 2, 700, 380
    face2d(c, cx, cy, sz)
    lf = font("sans", 92, 900); sf = font("sans", 30, 700)
    for txt, word, (x, y) in [("U", "Up", (cx, cy - sz / 2 - 105)), ("D", "Down", (cx, cy + sz / 2 + 85)),
                              ("L", "Left", (cx - sz / 2 - 120, cy)), ("R", "Right", (cx + sz / 2 + 120, cy))]:
        T(c, (x, y - 14), txt, lf, t["strong"], "mm"); T(c, (x, y + 52), word, sf, t["sub"], "mm")
    T(c, (cx, cy - 10), "F", font("sans", 120, 900), (255, 255, 255), "mm")
    T(c, (cx, cy + 62), "Front", sf, (255, 255, 255), "mm")
    block(c, 90, 1095, "B = Back, the face hidden behind.", font("sans", 38, 600), t["fg"], 900, 1.2, True)
    T(c, (W // 2, 1160), "always hold the cube the same way", hand, t["hand"], "ma")
    footer(c, t, 1, N, h); out.append(c)

    # 3 R = clockwise
    c = canvas(t)
    kicker(c, t, 150, "Rule 2")
    title(c, t, 215, "A letter alone =\nturn it clockwise", 80)
    cx, cy, sz = W // 2 - 60, 760, 400
    x0, y0, s, g = face2d(c, cx, cy, sz, hl=("col", 2))
    ax = x0 + g + 2 * (s + g) + s / 2 + sz * 0 + 0
    harrow(c, (cx + sz / 2 + 70, cy + 150), (cx + sz / 2 + 70, cy - 170), t["accent2"], 16, 46)
    pillbox(c, cx + sz / 2 + 70, cy + 230, "R", t["accent"], INK, 60, 900)
    block(c, 90, 1040, "R = Right face clockwise. Seen from the front, the right column goes UP.",
          font("sans", 40, 600), t["fg"], 880, 1.25, True)
    T(c, (W // 2, 1185), "clockwise = as if you faced that side", font("hand", 46, 700), t["hand"], "ma")
    footer(c, t, 2, N, h); out.append(c)

    # 4 prime and 2
    c = canvas(t)
    kicker(c, t, 150, "Rule 3")
    title(c, t, 215, "' and 2 change\nthe turn", 84)
    for k, (lab, desc, mode) in enumerate([("R'", "the other way", "down"), ("R2", "twice (180°)", "two")]):
        cx = 300 + k * 480; cy = 700; sz = 300
        face2d(c, cx, cy, sz, hl=("col", 2))
        axx = cx + sz / 2 + 48
        if mode == "down":
            harrow(c, (axx, cy - 130), (axx, cy + 130), t["accent2"], 14, 40)
        else:
            harrow(c, (axx, cy + 130), (axx, cy - 130), t["accent2"], 14, 40)
            harrow(c, (axx + 36, cy + 130), (axx + 36, cy - 130), t["accent2"], 14, 40)
        pillbox(c, cx, cy + 250, lab, t["accent"], INK, 60, 900)
        T(c, (cx, cy + 340), desc, font("sans", 38, 700), t["fg"], "ma")
    T(c, (W // 2, 1150), "' is read \"prime\"", font("hand", 50, 700), t["hand"], "ma")
    footer(c, t, 3, N, h); out.append(c)

    # 5 first algorithm
    c = canvas(t)
    kicker(c, t, 150, "Your first algorithm")
    title(c, t, 215, "R  U  R'  U'", 110, t["strong"])
    steps = [("R", ("col", 2), "up"), ("U", ("row", 0), "left"), ("R'", ("col", 2), "down"), ("U'", ("row", 0), "right")]
    for k, (lab, hl, dirn) in enumerate(steps):
        cx = 175 + (k % 2) * 0 + k * 243; cy = 610; sz = 190
        face2d(c, cx, cy, sz, hl=hl)
        L = 85
        vec = {"up": (0, -1), "down": (0, 1), "left": (-1, 0), "right": (1, 0)}[dirn]
        if hl[0] == "col": p = (cx + sz / 2 + 30, cy)
        else: p = (cx, cy - sz / 2 - 30)
        harrow(c, (p[0] - vec[0] * L, p[1] - vec[1] * L), (p[0] + vec[0] * L, p[1] + vec[1] * L), t["accent2"], 10, 28)
        T(c, (cx, cy + sz / 2 + 60), lab, font("sans", 52, 900), t["fg"], "ma")
    card(c, t, (90, 860, 990, 1150))
    fg = INK if t["card"] == (255, 255, 255) else t["fg"]
    block(c, 90, 900, "U = top layer. Its front row slides LEFT.", font("sans", 36, 700), fg, 820, 1.2, True)
    block(c, 90, 990, "Do these 4 moves 6 times in a row: the cube comes back to where it started.",
          font("sans", 36, 500), fg, 820, 1.25, True)
    sticker(c, "✨", 930, 860, 80, 10)
    footer(c, t, 4, N, h); out.append(c)

    # 6 CTA
    c = canvas(t)
    title(c, t, 230, "Now you can read\nany algorithm", 84)
    sticker(c, "🧩", 300, 620, 150, -10); sticker(c, "🔖", 760, 600, 130, 12)
    pillbox(c, W // 2 - 190, 840, "SAVE IT", t["accent"], INK, 44, 900, "🔖")
    pillbox(c, W // 2 + 200, 840, "FOLLOW", t["accent2"], INK, 44, 900, "➕")
    block(c, 90, 960, "Tomorrow: step 1 of the beginner's method (the white cross).",
          font("sans", 40, 600), t["fg"], 860, 1.25, True)
    T(c, (W // 2, 1120), "Did R U R' U' x6 work for you?", font("hand", 52, 700), t["hand"], "ma")
    footer(c, t, 5, N, h); out.append(c)
    return out

# =================== MATH HACKS — post 1: x11 ===================
def math_post(key):
    t = THEMES[key]; h = "mathacks.daily"; out = []
    A, Bc, S = YELLOW, BLUE, CORAL
    on_bg = t["fg"]

    # 1 cover
    c = canvas(t)
    kicker(c, t, 150, "Math hack · 01")
    title(c, t, 225, "Multiply by 11\nin 2 seconds", 100)
    digit_tiles(c, W // 2, 760, [("43", None, on_bg), ("×", None, t["sub"]), ("11", None, on_bg), ("=", None, t["sub"]), ("?", t["accent"], INK)], 190, 14)
    T(c, (W // 2, 960), "No calculator. No paper.", font("sans", 44, 700), t["sub"], "ma")
    T(c, (W // 2, 1060), "works for any 2-digit number", font("hand", 54, 700), t["hand"], "ma")
    sticker(c, "⚡", 950, 520, 100, 12)
    footer(c, t, 0, N, h); out.append(c)

    # 2 the trick
    c = canvas(t)
    kicker(c, t, 150, "The trick")
    title(c, t, 215, "Split. Add. Insert.", 88)
    digit_tiles(c, W // 2, 520, [("4", A, INK), ("3", Bc, INK)], 170)
    T(c, (W // 2, 640), "1. split the two digits apart", font("sans", 38, 700), on_bg, "ma")
    digit_tiles(c, W // 2, 790, [("4", A, INK), ("+", None, t["sub"]), ("3", Bc, INK), ("=", None, t["sub"]), ("7", S, INK)], 130)
    T(c, (W // 2, 890), "2. add them", font("sans", 38, 700), on_bg, "ma")
    digit_tiles(c, W // 2, 1050, [("4", A, INK), ("7", S, INK), ("3", Bc, INK)], 150)
    T(c, (W // 2, 1160), "3. put the sum in the middle → 473", font("sans", 38, 700), on_bg, "ma")
    footer(c, t, 1, N, h); out.append(c)

    # 3 another example
    c = canvas(t)
    kicker(c, t, 150, "Again")
    title(c, t, 215, "62 × 11 = ?", 100)
    digit_tiles(c, W // 2, 560, [("6", A, INK), ("+", None, t["sub"]), ("2", Bc, INK), ("=", None, t["sub"]), ("8", S, INK)], 140)
    harrow(c, (W // 2, 660), (W // 2, 790), t["accent2"], 14, 40)
    digit_tiles(c, W // 2, 900, [("6", A, INK), ("8", S, INK), ("2", Bc, INK)], 180)
    T(c, (W // 2, 1060), "62 × 11 = 682", font("sans", 56, 900), on_bg, "ma")
    T(c, (W // 2, 1150), "that's it. really.", font("hand", 54, 700), t["hand"], "ma")
    footer(c, t, 2, N, h); out.append(c)

    # 4 carry case
    c = canvas(t)
    kicker(c, t, 150, "The catch")
    title(c, t, 215, "What if the sum\nis 10 or more?", 86)
    digit_tiles(c, W // 2, 560, [("87", None, on_bg), ("×", None, t["sub"]), ("11", None, on_bg)], 130)
    digit_tiles(c, W // 2, 720, [("8", A, INK), ("+", None, t["sub"]), ("7", Bc, INK), ("=", None, t["sub"]), ("15", S, INK)], 130)
    block(c, 90, 820, "Keep the 5 in the middle. Add the 1 to the first digit: 8 + 1 = 9.",
          font("sans", 38, 600), on_bg, 880, 1.25, True)
    digit_tiles(c, W // 2, 1040, [("9", A, INK), ("5", S, INK), ("7", Bc, INK)], 160)
    T(c, (W // 2, 1150), "87 × 11 = 957", font("sans", 50, 900), on_bg, "ma")
    footer(c, t, 3, N, h); out.append(c)

    # 5 your turn
    c = canvas(t)
    kicker(c, t, 150, "Your turn")
    title(c, t, 215, "Solve them in\nyour head", 92)
    for k, q in enumerate(["54 × 11", "76 × 11"]):
        card(c, t, (150, 560 + k * 230, 930, 740 + k * 230), 40)
        fg = INK if t["card"] == (255, 255, 255) else t["fg"]
        T(c, (W // 2, 650 + k * 230), q + " = ?", font("sans", 76, 900), fg, "mm")
    T(c, (W // 2, 1080), "answers on the next slide", font("hand", 54, 700), t["hand"], "ma")
    sticker(c, "⏱️", 905, 520, 100, 10)
    footer(c, t, 4, N, h); out.append(c)

    # 6 answers + CTA
    c = canvas(t)
    title(c, t, 200, "Answers", 90)
    digit_tiles(c, W // 2, 440, [("54", None, on_bg), ("→", None, t["sub"]), ("594", t["accent"], INK)], 130)
    digit_tiles(c, W // 2, 610, [("76", None, on_bg), ("→", None, t["sub"]), ("836", t["accent"], INK)], 130)
    T(c, (W // 2, 720), "7 + 6 = 13 → keep 3, carry 1 → 836", font("sans", 34, 600), t["sub"], "ma")
    pillbox(c, W // 2 - 190, 880, "SAVE IT", t["accent"], INK, 44, 900, "🔖")
    pillbox(c, W // 2 + 200, 880, "FOLLOW", t["accent2"], INK, 44, 900, "➕")
    T(c, (W // 2, 1010), "Tomorrow: square any number ending in 5", font("sans", 36, 600), on_bg, "ma")
    T(c, (W // 2, 1110), "Did you get both right?", font("hand", 56, 700), t["hand"], "ma")
    footer(c, t, 5, N, h); out.append(c)
    return out

if __name__ == "__main__":
    import os
    for name, fn in [("cube", cube_post), ("math", math_post)]:
        for key in "AB":
            d = f"/home/claude/brand2/out/{name}_{key}"
            paths = save_all(fn(key), d)
            contact(paths, f"/home/claude/brand2/out/{name}_{key}_apercu.png")
    # sanity checks of the math content
    assert 43 * 11 == 473 and 62 * 11 == 682 and 87 * 11 == 957 and 54 * 11 == 594 and 76 * 11 == 836
    print("ok")
