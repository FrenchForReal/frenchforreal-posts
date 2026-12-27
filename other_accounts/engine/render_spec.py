"""Spec-driven carousel renderer for solvethecube.daily and mathacks.daily (theme B: cream + grid paper).

Usage: python3 render_spec.py spec.json OUTDIR
Runs all checks in the spec first (cube algorithms through a cube simulator, math through Python);
refuses to render if any check fails. Writes 01.png..NN.png and apercu.png in OUTDIR.

Spec format (JSON):
{
  "account": "solvethecube" | "mathacks",
  "checks": {
     "math": ["43*11 == 473", ...],                      # python expressions, must be True
     "cube": [{"setup": "<moves>", "alg": "<moves>", "expect": "solved"}]   # setup then alg must give solved cube
  },
  "slides": [ {"layout": "...", ...}, ... ]   # 5 to 8 slides
}

Layouts (all text fields plain text, NO emoji inside text; emoji only in 'sticker'):
  cover   : kicker, title, visual, pill (optional), sub, sticker (optional emoji)
  explain : kicker, title, visual (optional), body (optional), hand (optional)
  steps   : kicker, title, items: [ {"label": "1", "text": "..."} ] (2-4 items), hand (optional)
  quiz    : kicker, title, visual (optional), body (optional), hand (e.g. "answer on the next slide")
  cta     : title, body, hand, stickers (two emoji, optional)

Visuals (cube):
  {"type": "iso",  "setup": "<moves from solved>", "alg": "<optional: show the case this alg solves>"}
       -> 3D cube, yellow on top, green front, orange right. If "alg" is given, the setup is its inverse.
  {"type": "face", "face": "F"|"U", "setup": "...", "hl": ["col"|"row", 0-2] (optional),
       "arrow": "up"|"down"|"left"|"right"|"cw"|"ccw" (optional), "label": "R" (optional)}
       "cols": "XWXWWWXWX" (optional, explicit stickers; X = grey) ; iso also accepts explicit "top","right","front"
  {"type": "ll",   "setup": "..." or "alg": "..."}  -> top view of the last layer with side stickers (OLL/PLL cases)
  {"type": "alg",  "moves": "R U R' U'"}            -> big move pills
  {"type": "faces_row", "items": [ {"label": "R", "hl": ["col",2], "arrow": "up"}, ... ]} (2-4 mini solved faces)
Visuals (math):
  {"type": "tiles", "rows": [ [["43","none"],["x","sub"],["11","none"],["=","sub"],["?","yellow"]] ], "size": 150}
       colors: yellow, blue, coral, white, none (plain text), sub (grey symbol)
  {"type": "big", "text": "62 x 11 = 682"}
  {"type": "cards", "items": ["54 x 11 = ?", "76 x 11 = ?"]}
Use the real characters × ÷ − → in text (the fonts support them).
"""
import json, sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine2 import *
import pycuber as pc

T_ = THEMES["B"]
HANDLES = {"solvethecube": "solvethecube.daily", "mathacks": "mathacks.daily"}
PC2C = {"y": "Y", "w": "W", "g": "G", "b": "B", "r": "R", "o": "O"}
TILE = {"yellow": YELLOW, "blue": BLUE, "coral": CORAL, "white": (255, 255, 255)}

# ---------------- checks ----------------
def inverse(moves):
    return str(pc.Formula(moves).reverse())

def state(setup="", alg=None):
    c = pc.Cube()
    s = inverse(alg) if alg else setup
    if s.strip(): c(pc.Formula(s))
    return c

def face_str(c, f):
    return "".join(PC2C[str(x)[1]] for row in c.get_face(f) for x in row)

def run_checks(spec):
    ch = spec.get("checks", {})
    for e in ch.get("math", []):
        if eval(e, {"__builtins__": {}}, {}) is not True:
            raise SystemExit(f"MATH CHECK FAILED: {e}")
    for k in ch.get("cube", []):
        c = pc.Cube()
        if k.get("setup", "").strip(): c(pc.Formula(k["setup"]))
        c(pc.Formula(k["alg"]))
        if k.get("expect", "solved") == "solved" and c != pc.Cube():
            raise SystemExit(f"CUBE CHECK FAILED: setup '{k.get('setup')}' + alg '{k['alg']}' is not solved")
    n = len(spec["slides"])
    if not 5 <= n <= 8: raise SystemExit("need 5 to 8 slides")
    emoji_range = lambda s: any(ord(ch_) > 0x2700 and ch_ not in "×÷−→←↑↓°′" for ch_ in s)
    for sl in spec["slides"]:
        for key in ("kicker", "title", "body", "hand", "sub", "pill"):
            if key in sl and emoji_range(sl[key]): raise SystemExit(f"emoji in text field {key}: {sl[key]}")

# ---------------- visuals ----------------
def ll_view(c, cx, cy, size):
    """Top view of the U layer with the side stickers of the top row of F, R, B, L."""
    d = ImageDraw.Draw(c); cube = state_of_visual
    U = face_str(cube, "U"); F = face_str(cube, "F")[:3]; R = face_str(cube, "R")[:3]
    B = face_str(cube, "B")[:3]; L = face_str(cube, "L")[:3]
    s = size / 3.6; g = s * 0.1; x0 = cx - 1.5 * s; y0 = cy - 1.5 * s
    d.rounded_rectangle((x0 - s * 0.45, y0 - s * 0.45, x0 + 3 * s + s * 0.45, y0 + 3 * s + s * 0.45), s * 0.25, fill=GAP)
    for i in range(3):
        for j in range(3):
            x = x0 + j * s; y = y0 + i * s
            d.rounded_rectangle((x + g, y + g, x + s - g, y + s - g), s * 0.16, fill=CUBE[U[3 * i + j]])
    t = s * 0.32
    for j in range(3):  # B on top (reversed), F at bottom
        x = x0 + j * s
        d.rounded_rectangle((x + g, y0 - t - g * 0.3, x + s - g, y0 - g * 0.3), 6, fill=CUBE[B[2 - j]])
        d.rounded_rectangle((x + g, y0 + 3 * s + g * 0.3, x + s - g, y0 + 3 * s + t + g * 0.3), 6, fill=CUBE[F[j]])
    for i in range(3):  # L on left, R on right
        y = y0 + i * s
        d.rounded_rectangle((x0 - t - g * 0.3, y + g, x0 - g * 0.3, y + s - g), 6, fill=CUBE[L[i]])
        d.rounded_rectangle((x0 + 3 * s + g * 0.3, y + g, x0 + 3 * s + t + g * 0.3, y + s - g), 6, fill=CUBE[R[2 - i]])

state_of_visual = None

def arrow_for(c, cx, cy, sz, hl, arrow, color):
    if not arrow: return
    if arrow in ("cw", "ccw"):
        d = ImageDraw.Draw(c); r = sz * 0.62
        box = (cx - r, cy - r, cx + r, cy + r)
        d.arc(box, 200, 330, fill=color, width=12)
        a = math.radians(330 if arrow == "cw" else 200)
        tip = (cx + r * math.cos(a), cy + r * math.sin(a))
        back = math.radians(318 if arrow == "cw" else 212)
        harrow(c, (cx + r * math.cos(back), cy + r * math.sin(back)), tip, color, 12, 34)
        return
    v = {"up": (0, -1), "down": (0, 1), "left": (-1, 0), "right": (1, 0)}[arrow]
    L = sz * 0.42
    if hl and hl[0] == "col":
        px = cx - sz / 2 + sz * (hl[1] * 2 + 1) / 6
        px = cx + sz / 2 + 45 if hl[1] == 2 else (cx - sz / 2 - 45 if hl[1] == 0 else px)
        p = (px, cy)
    elif hl and hl[0] == "row":
        py = cy - sz / 2 - 45 if hl[1] == 0 else (cy + sz / 2 + 45 if hl[1] == 2 else cy)
        p = (cx, py)
    else:
        p = (cx, cy)
    harrow(c, (p[0] - v[0] * L, p[1] - v[1] * L), (p[0] + v[0] * L, p[1] + v[1] * L), color, 12, 36)

def draw_visual(c, v, cy, box_h=430):
    global state_of_visual
    t = T_; typ = v["type"]
    if typ == "iso":
        if "top" in v:  # illustrative cube, explicit faces (X = grey 'any colour')
            im = iso_cube(int(box_h * 0.95), v["top"], v["right"], v["front"])
        else:
            cube = state(v.get("setup", ""), v.get("alg"))
            # iso_cube draws index 3j+i at (i along the U-R edge, j along the U-F edge) from the UFR vertex
            # for the top, and from the UFR vertex going left for the front: remap the real faces to that.
            U, R, F = face_str(cube, "U"), face_str(cube, "R"), face_str(cube, "F")
            top = "".join(U[8 - 3 * i - j] for j in range(3) for i in range(3))
            front = "".join(F[3 * j + 2 - i] for j in range(3) for i in range(3))
            im = iso_cube(int(box_h * 0.95), top, R, front)
        place(c, shadowed(im, (10, 14), 14, 90), W // 2, cy)
    elif typ == "face":
        cube = state(v.get("setup", ""), v.get("alg"))
        sz = box_h * 0.82
        cols = v.get("cols") or face_str(cube, v.get("face", "F"))
        face2d(c, W // 2, cy, sz, cols, v.get("hl"))
        arrow_for(c, W // 2, cy, sz, v.get("hl"), v.get("arrow"), t["accent2"])
        if v.get("label"):
            pillbox(c, W // 2 + sz / 2 + 140, cy, v["label"], t["accent"], INK, 60, 900)
    elif typ == "ll":
        state_of_visual = state(v.get("setup", ""), v.get("alg"))
        ll_view(c, W // 2, cy, box_h * 0.95)
    elif typ == "alg":
        moves = v["moves"].split()
        f = font("sans", 64, 900); d = ImageDraw.Draw(c)
        rows = [moves[i:i + 4] for i in range(0, len(moves), 4)]
        for r_i, row in enumerate(rows):
            y = cy - (len(rows) - 1) * 70 + r_i * 140
            ws = [max(120, d.textlength(m, font=f) + 60) for m in row]; tot = sum(ws) + 24 * (len(row) - 1)
            x = W / 2 - tot / 2
            for m, w in zip(row, ws):
                fill = t["accent"] if "'" not in m else CORAL
                d.rounded_rectangle((x, y - 55, x + w, y + 55), 30, fill=fill)
                d.text((x + w / 2, y), m, font=f, fill=INK, anchor="mm"); x += w + 24
    elif typ == "faces_row":
        items = v["items"]; n = len(items); sz = min(220, 860 / n - 60)
        for k, it in enumerate(items):
            cx = W / 2 + (k - (n - 1) / 2) * (860 / n)
            face2d(c, cx, cy, sz, "GGGGGGGGG", it.get("hl"))
            arrow_for(c, cx, cy, sz, it.get("hl"), it.get("arrow"), t["accent2"])
            T(c, (cx, cy + sz / 2 + 70), it.get("label", ""), font("sans", 50, 900), t["fg"], "ma")
    elif typ == "tiles":
        rows = v["rows"]; size = v.get("size", 150); n = len(rows)
        for k, row in enumerate(rows):
            y = cy + (k - (n - 1) / 2) * (size + 40)
            items = []
            for txt, col in row:
                if col == "none": items.append((txt, None, t["fg"]))
                elif col == "sub": items.append((txt, None, t["sub"]))
                else: items.append((txt, TILE[col], INK))
            digit_tiles(c, W // 2, y, items, size)
    elif typ == "big":
        T(c, (W // 2, cy), v["text"], font("sans", v.get("size", 96), 900), t["fg"], "mm")
    elif typ == "cards":
        items = v["items"]; n = len(items)
        for k, q in enumerate(items):
            y = cy + (k - (n - 1) / 2) * 220
            card(c, t, (150, y - 90, 930, y + 90), 40)
            T(c, (W // 2, y), q, font("sans", 72, 900), INK, "mm")

# ---------------- layouts ----------------
def L_cover(c, s):
    t = T_
    kicker(c, t, 150, s["kicker"])
    y = title(c, t, 225, s["title"], s.get("title_size", 96))
    if s.get("visual"): draw_visual(c, s["visual"], max(y + 260, 700), 420)
    if s.get("pill"): pillbox(c, W // 2, 1075, s["pill"], t["accent"], INK, 60, 900)
    if s.get("sub"): T(c, (W // 2, 1158), s["sub"], font("sans", 36, 600), t["sub"], "ma")
    if s.get("sticker"): sticker(c, s["sticker"], 945, 1000, 100, 10)

def L_explain(c, s):
    t = T_
    kicker(c, t, 150, s["kicker"])
    y = title(c, t, 215, s["title"], s.get("title_size", 80))
    vis = s.get("visual"); body = s.get("body")
    if vis:
        bl = len(wrap(ImageDraw.Draw(c), body, font("sans", 40, 600), 880)) if body else 0
        top_of_body = min(1000, 1150 - bl * 51) if body else 1150
        vy = (y + top_of_body) / 2
        draw_visual(c, vis, vy, 400 if body else 480)
    if body:
        bf = font("sans", 40, 600)
        nl = len(wrap(ImageDraw.Draw(c), body, bf, 880))
        by = min(1000, 1150 - nl * int(40 * 1.28)) if vis else y + 60
        if vis and by < 1000:  # long body: redraw nothing, visual already placed higher
            pass
        block(c, 90, by, body, bf, t["fg"], 880, 1.28, True)
    if s.get("hand"): T(c, (W // 2, 1185), s["hand"], font("hand", 48, 700), t["hand"], "ma")

def L_steps(c, s):
    t = T_
    kicker(c, t, 150, s["kicker"])
    y = title(c, t, 215, s["title"], s.get("title_size", 80)) + 40
    items = s["items"]; avail = 1130 - y; h = min(200, avail / len(items) - 24)
    for k, it in enumerate(items):
        y0 = y + k * (h + 24)
        card(c, t, (90, y0, 990, y0 + h), 32)
        ImageDraw.Draw(c).ellipse((120, y0 + h / 2 - 40, 200, y0 + h / 2 + 40), fill=t["accent"])
        T(c, (160, y0 + h / 2), it["label"], font("sans", 44, 900), INK, "mm")
        lines = wrap(ImageDraw.Draw(c), it["text"], font("sans", 36, 600), 740)
        ty = y0 + h / 2 - len(lines) * 22
        for ln in lines:
            T(c, (230, ty), ln, font("sans", 36, 600), INK); ty += 44
    if s.get("hand"): T(c, (W // 2, 1185), s["hand"], font("hand", 48, 700), t["hand"], "ma")

def L_quiz(c, s):
    L_explain(c, s)
    if s.get("sticker", "⏱️"): sticker(c, s.get("sticker", "⏱️"), 930, 470, 95, 10)

def L_cta(c, s):
    t = T_
    y = title(c, t, 230, s["title"], s.get("title_size", 84))
    st = s.get("stickers", ["🔖", "✨"])
    sticker(c, st[0], 310, 600, 140, -10); sticker(c, st[1], 770, 590, 120, 12)
    pillbox(c, W // 2 - 190, 840, "SAVE IT", t["accent"], INK, 44, 900, "🔖")
    pillbox(c, W // 2 + 200, 840, "FOLLOW", t["accent2"], INK, 44, 900, "➕")
    if s.get("body"): block(c, 90, 960, s["body"], font("sans", 40, 600), t["fg"], 860, 1.25, True)
    if s.get("hand"): T(c, (W // 2, 1130), s["hand"], font("hand", 52, 700), t["hand"], "ma")

LAYOUTS = {"cover": L_cover, "explain": L_explain, "steps": L_steps, "quiz": L_quiz, "answer": L_explain, "cta": L_cta}

def build(spec, outdir):
    run_checks(spec)
    h = HANDLES[spec["account"]]; n = len(spec["slides"]); out = []
    for i, s in enumerate(spec["slides"]):
        c = canvas(T_); LAYOUTS[s["layout"]](c, s); footer(c, T_, i, n, h); out.append(c)
    paths = save_all(out, outdir)
    contact(paths, os.path.join(outdir, "apercu.png"))
    return paths

if __name__ == "__main__":
    # optional 3rd arg "--reel": hide the "swipe" pill (slides meant for a video Reel)
    if "--reel" in sys.argv[3:]:
        import engine2; engine2.SHOW_SWIPE = False
    spec = json.load(open(sys.argv[1]))
    print("\n".join(build(spec, sys.argv[2])))
