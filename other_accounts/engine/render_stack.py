"""Spec-driven carousel renderer for solvethecube.daily and mathacks.daily (theme B: cream grid paper).
Usage: python3 render_stack.py spec.json OUTDIR
spec = {"account": "cube"|"math", "slides": [ {"els": [...], "sticker": ["🤯", x, y, size, angle]} ... ]}
Elements (stacked vertically, auto-centred):
  {"t":"kicker","text"}  {"t":"title","text","size":88,"color":"fg|strong"}  {"t":"text","text","size":40,"weight":600,"color":"fg|sub|strong"}
  {"t":"hand","text","size":52}  {"t":"pill","text","size":60}  {"t":"gap","h":40}
  {"t":"tiles","items":[["4","A"],["+",null]],"size":150}   colours: A yellow, B blue, S coral, C white card, null = plain text
  {"t":"card","lines":["..."],"size":40}  {"t":"cards","lines":["54 × 11 = ?","76 × 11 = ?"],"size":72}
  {"t":"cube","setup":"<alg applied to solved cube>","size":380}  or  {"t":"cube","U":"9 chars","F":"...","R":"...","size":380}
  {"t":"face","setup":"<alg>","move":"R","label":"R","size":360} or {"t":"face","cols":"9 chars (W Y R O B G X=grey)", "move":...}
  {"t":"faces","items":[{"move":"R","label":"R"},...],"size":190}   (row of small front faces)
  {"t":"moves","alg":"R U R' U'","size":56}   (row of move pills)
  {"t":"cta2"}   (SAVE IT + FOLLOW pills)
Text fields must not contain emoji (use the slide "sticker" for emoji).
"""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine2 import *          # noqa
import cubesim as cs

HANDLES = {"cube": "solvethecube.daily", "math": "mathacks.daily"}
TILE = {"A": YELLOW, "B": BLUE, "S": CORAL, "C": (255, 255, 255)}
COLMAP = {"W": (250, 250, 250), "Y": (255, 213, 0), "R": (220, 40, 50), "O": (255, 128, 0),
          "B": (0, 82, 186), "G": (0, 155, 72), "X": (190, 194, 204)}
TOP, BOTTOM, GAPY = 120, 1215, 34

def col(t, name):
    return {"fg": t["fg"], "sub": t["sub"], "strong": t["strong"], "hand": t["hand"]}.get(name or "fg", t["fg"])

# ---------- cube helpers ----------
def front_cols(setup):
    return cs.face_colors(cs.apply(cs.solved(), setup or ""), "F")

MOVE_VIEW = {  # how a move looks on the FRONT face: (highlight, arrow direction)
    "R": (("col", 2), "up"), "R'": (("col", 2), "down"), "R2": (("col", 2), "up2"),
    "L": (("col", 0), "down"), "L'": (("col", 0), "up"), "L2": (("col", 0), "down2"),
    "U": (("row", 0), "left"), "U'": (("row", 0), "right"), "U2": (("row", 0), "left2"),
    "D": (("row", 2), "right"), "D'": (("row", 2), "left"), "D2": (("row", 2), "right2"),
    "M": (("col", 1), "down"), "M'": (("col", 1), "up"), "M2": (("col", 1), "down2"),
    "E": (("row", 1), "right"), "E'": (("row", 1), "left"), "E2": (("row", 1), "right2"),
    "F": (None, "cw"), "F'": (None, "ccw"), "F2": (None, "cw2"),
}

def draw_face(c, t, cx, cy, size, cols, move=None, label=None):
    hl, arr = MOVE_VIEW.get(move, (None, None)) if move else (None, None)
    d = ImageDraw.Draw(c); x0, y0 = cx - size / 2, cy - size / 2
    d.rounded_rectangle((x0, y0, x0 + size, y0 + size), size * 0.08, fill=GAP)
    g = size * 0.035; s = (size - 4 * g) / 3
    for i in range(3):
        for j in range(3):
            x = x0 + g + j * (s + g); y = y0 + g + i * (s + g)
            on = hl and ((hl[0] == "col" and hl[1] == j) or (hl[0] == "row" and hl[1] == i))
            if on: d.rounded_rectangle((x - 7, y - 7, x + s + 7, y + s + 7), s * 0.22, fill=YELLOW)
            d.rounded_rectangle((x, y, x + s, y + s), s * 0.18, fill=COLMAP[cols[3 * i + j]])
    A = t["accent2"]; w = max(8, int(size * 0.04)); hd = max(22, int(size * 0.11)); L = size * 0.42
    if arr:
        base = arr.rstrip("2"); dbl = arr.endswith("2")
        if hl and hl[0] == "col":
            ax = x0 + size + size * 0.16
            p0, p1 = ((ax, cy + L), (ax, cy - L)) if base == "up" else ((ax, cy - L), (ax, cy + L))
            harrow(c, p0, p1, A, w, hd)
            if dbl: harrow(c, (p0[0] + w * 3, p0[1]), (p1[0] + w * 3, p1[1]), A, w, hd)
        elif hl and hl[0] == "row":
            ay = y0 - size * 0.16
            p0, p1 = ((cx + L, ay), (cx - L, ay)) if base == "left" else ((cx - L, ay), (cx + L, ay))
            harrow(c, p0, p1, A, w, hd)
            if dbl: harrow(c, (p0[0], p0[1] - w * 3), (p1[0], p1[1] - w * 3), A, w, hd)
        else:  # F turns: curved arrow around the face
            r = size * 0.66; box = (cx - r, cy - r, cx + r, cy + r)
            ImageDraw.Draw(c).arc(box, 200, 330, fill=A, width=w)
            ang = math.radians(330 if base == "cw" else 200)
            tip = (cx + r * math.cos(ang), cy + r * math.sin(ang))
            dirv = (-math.sin(ang), math.cos(ang)) if base == "cw" else (math.sin(ang), -math.cos(ang))
            harrow(c, (tip[0] - dirv[0] * 30, tip[1] - dirv[1] * 30), (tip[0] + dirv[0] * 6, tip[1] + dirv[1] * 6), A, w, hd)
            if dbl: T(c, (cx, cy - r - 30), "x2", font("sans", 40, 900), A, "mm")
    if label:
        pillbox(c, cx, cy + size / 2 + 62, label, t["accent"], INK, max(34, int(size * 0.15)), 900)

def iso_from_faces(size, U, F, R):
    """Isometric cube drawn from 3 face strings (as returned by face_colors)."""
    S = size * 2; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    k = S / 7.2; cx, cy = S / 2, S / 2
    def P(x, y, z): return (cx + (x - z) * 0.866 * k, cy + (-y + (x + z) * 0.5) * k)
    faces = {"U": ((0, 1.5, 0), (1, 0, 0), (0, 0, 1), U), "F": ((0, 0, 1.5), (1, 0, 0), (0, -1, 0), F),
             "R": ((1.5, 0, 0), (0, 0, -1), (0, -1, 0), R)}
    for name in ("U", "F", "R"):
        c0, u, v, cols = faces[name]
        def corner(a, b):
            return P(c0[0] + a * u[0] + b * v[0], c0[1] + a * u[1] + b * v[1], c0[2] + a * u[2] + b * v[2])
        d.polygon([corner(-1.5, -1.5), corner(1.5, -1.5), corner(1.5, 1.5), corner(-1.5, 1.5)], fill=GAP)
        for row in range(3):
            for cc in range(3):
                a0, b0 = cc - 1.5, row - 1.5
                pts = [(a0 + 0.09, b0 + 0.09), (a0 + 0.91, b0 + 0.09), (a0 + 0.91, b0 + 0.91), (a0 + 0.09, b0 + 0.91)]
                d.polygon([corner(a, b) for a, b in pts], fill=COLMAP[cols[3 * row + cc]])
    im = im.crop(im.getbbox())
    return im.resize((size, int(size * im.height / im.width)), Image.LANCZOS)

# ---------- measuring ----------
def top_extra(e):
    m = e.get("move", ""); s = e.get("size", 360)
    if m.startswith(("U", "D", "E")): return int(s * 0.2)
    if m.startswith("F"): return int(s * 0.32)
    return 0

def lines_of(text, f, maxw=900):
    d = ImageDraw.Draw(Image.new("RGB", (10, 10))); return wrap(d, text, f, maxw)

def measure(t, e):
    k = e["t"]
    if k == "kicker": return 62
    if k == "title":
        f = font(t["title"], e.get("size", 88), t["tw"]); return int(len(lines_of(e["text"], f, 920)) * f.size * 1.12)
    if k == "text":
        f = font("sans", e.get("size", 40), e.get("weight", 600)); return int(len(lines_of(e["text"], f, e.get("maxw", 880))) * f.size * 1.28)
    if k == "hand": return int(e.get("size", 52) * 1.25)
    if k == "pill": return int(e.get("size", 60) * 1.9)
    if k == "gap": return e.get("h", 40)
    if k == "tiles": return e.get("size", 150)
    if k == "card":
        f = font("sans", e.get("size", 40), 600)
        n = sum(len(lines_of(l, f, 760)) for l in e["lines"]); return int(n * f.size * 1.3 + 90)
    if k == "cards": return len(e["lines"]) * (e.get("size", 72) * 2 + 40) - 40
    if k == "cube": return int(e.get("size", 380) * 1.15)
    if k == "face": return e.get("size", 360) + (110 if e.get("label") else 0) + top_extra(e)
    if k == "faces": return e.get("size", 190) + 150
    if k == "moves": return int(e.get("size", 56) * 1.9)
    if k == "cta2": return 100
    raise ValueError(k)

# ---------- drawing ----------
def draw(c, t, e, y):
    k = e["t"]; h = measure(t, e)
    if k == "kicker": kicker(c, t, y + 30, e["text"])
    elif k == "title":
        f = font(t["title"], e.get("size", 88), t["tw"]); block(c, 80, y, e["text"], f, col(t, e.get("color")), 920, 1.12, True)
    elif k == "text":
        f = font("sans", e.get("size", 40), e.get("weight", 600)); block(c, 100, y, e["text"], f, col(t, e.get("color")), e.get("maxw", 880), 1.28, True)
    elif k == "hand": T(c, (W // 2, y), e["text"], font("hand", e.get("size", 52), 700), t["hand"], "ma")
    elif k == "pill": pillbox(c, W // 2, y + h / 2, e["text"], t["accent"], INK, e.get("size", 60), 900)
    elif k == "tiles":
        items = [(tx, TILE.get(cl) if cl else None, INK if cl else t["fg"]) for tx, cl in e["items"]]
        digit_tiles(c, W // 2, y + h / 2, items, e.get("size", 150), e.get("gap", 16))
    elif k == "card":
        card(c, t, (110, y, 970, y + h), 36); f = font("sans", e.get("size", 40), 600); yy = y + 45
        for l in e["lines"]: yy = block(c, 120, yy, l, f, INK, 760, 1.3, True)
    elif k == "cards":
        s = e.get("size", 72); hh = s * 2
        for i, l in enumerate(e["lines"]):
            yy = y + i * (hh + 40); card(c, t, (150, yy, 930, yy + hh), 40)
            T(c, (W // 2, yy + hh / 2), l, font("sans", s, 900), INK, "mm")
    elif k == "cube":
        if "setup" in e:
            st = cs.apply(cs.solved(), e["setup"]); U, F, R = (cs.face_colors(st, f) for f in "UFR")
        else: U, F, R = e["U"], e["F"], e["R"]
        im = iso_from_faces(e.get("size", 380), U, F, R)
        place(c, shadowed(im, (10, 14), 14, 100), W // 2, y + h / 2)
    elif k == "face":
        cols = e.get("cols") or front_cols(e.get("setup", ""))
        s = e.get("size", 360)
        draw_face(c, t, W // 2 - (40 if e.get("move", "")[:1] in "RLM" else 0), y + top_extra(e) + s / 2, s, cols, e.get("move"), e.get("label"))
    elif k == "faces":
        n = len(e["items"]); s = e.get("size", 190); step = min(260, 900 / n); x0 = W / 2 - step * (n - 1) / 2
        for i, it in enumerate(e["items"]):
            cols = it.get("cols") or front_cols(it.get("setup", ""))
            draw_face(c, t, x0 + i * step - 12, y + 60 + s / 2, s, cols, it.get("move"), None)
            if it.get("label"): T(c, (x0 + i * step, y + 60 + s + 45), it["label"], font("sans", 50, 900), t["fg"], "ma")
    elif k == "moves":
        toks = e["alg"].split(); s = e.get("size", 56); f = font("sans", s, 900); d = ImageDraw.Draw(c)
        ws = [d.textlength(tk, font=f) + 44 for tk in toks]; total = sum(ws) + 14 * (len(toks) - 1); x = W / 2 - total / 2
        for tk, w in zip(toks, ws):
            d.rounded_rectangle((x, y, x + w, y + s * 1.6), s * 0.4, fill=t["accent"]); d.text((x + w / 2, y + s * 0.8), tk, font=f, fill=INK, anchor="mm"); x += w + 14
    elif k == "cta2":
        pillbox(c, W // 2 - 190, y + 50, "SAVE IT", t["accent"], INK, 44, 900, "🔖")
        pillbox(c, W // 2 + 200, y + 50, "FOLLOW", t["accent2"], INK, 44, 900, "➕")
    return h

def render_slide(t, sl, i, n, handle):
    c = canvas(t); els = sl["els"]
    hs = [measure(t, e) for e in els]; total = sum(hs) + GAPY * (len(els) - 1)
    y = TOP + max(0, (BOTTOM - TOP - total) / 2)
    if total > BOTTOM - TOP + 40: raise SystemExit(f"slide {i+1} too tall: {total}px")
    for e, h in zip(els, hs):
        draw(c, t, e, y); y += h + GAPY
    if sl.get("sticker"):
        ch, x, yy, size, *ang = sl["sticker"]; sticker(c, ch, x, yy, size, ang[0] if ang else 0)
    footer(c, t, i, n, handle)
    return c

def build(spec, outdir):
    t = THEMES["B"]; handle = HANDLES[spec["account"]]; n = len(spec["slides"])
    os.makedirs(outdir, exist_ok=True); paths = []
    for i, sl in enumerate(spec["slides"]):
        im = render_slide(t, sl, i, n, handle).convert("RGB")
        p = os.path.join(outdir, f"{i+1:02d}.png"); im.save(p); paths.append(p)
    contact(paths, os.path.join(outdir, "apercu.png"))
    return paths

if __name__ == "__main__":
    spec = json.load(open(sys.argv[1])); build(spec, sys.argv[2]); print("rendered", sys.argv[2])
