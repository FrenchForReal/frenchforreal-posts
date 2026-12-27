"""Carousel renderer for solvethecube.daily and mathacks.daily — two themes (navy / light)."""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "engine"))
from render import font, wrap, emoji_img, outlined, shadowed, place
from PIL import Image, ImageDraw, ImageFilter

W, H = 1080, 1350
NAVY = (27, 42, 74); NAVY2 = (38, 56, 95); CREAM = (246, 240, 228); INK = (24, 28, 40)
CORAL = (240, 110, 110); YELLOW = (244, 196, 80); BLUE = (90, 170, 240); MUTED = (150, 160, 180)
CUBE = {"W": (250, 250, 250), "Y": (255, 213, 0), "R": (220, 40, 50), "O": (255, 128, 0),
        "B": (0, 82, 186), "G": (0, 155, 72), "X": (172, 178, 190)}
GAP = (14, 16, 22)

THEMES = {
    "A": dict(bg=NAVY, fg=CREAM, sub=MUTED, card=NAVY2, accent=YELLOW, accent2=CORAL, title="serif",
              tw=800, grid="dots", hand=YELLOW, strong=YELLOW, ink_on_accent=INK),
    "B": dict(bg=CREAM, fg=INK, sub=(95, 100, 115), card=(255, 255, 255), accent=YELLOW, accent2=CORAL,
              title="sans", tw=900, grid="paper", hand=CORAL, strong=(214, 72, 60), ink_on_accent=INK),
}

# ---------------- basics ----------------
def canvas(t):
    c = Image.new("RGBA", (W, H), t["bg"] + (255,))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    if t["grid"] == "dots":
        for x in range(30, W, 44):
            for y in range(30, H, 44):
                d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(255, 255, 255, 22))
    else:
        for x in range(0, W, 54): d.line((x, 0, x, H), fill=(120, 140, 180, 38), width=2)
        for y in range(0, H, 54): d.line((0, y, W, y), fill=(120, 140, 180, 38), width=2)
    c.alpha_composite(lay)
    return c

def T(c, xy, text, f, fill, anchor="la"):
    ImageDraw.Draw(c).text(xy, text, font=f, fill=fill, anchor=anchor)

def block(c, x, y, text, f, fill, maxw, gap=1.22, anchor_center=False):
    d = ImageDraw.Draw(c); lines = wrap(d, text, f, maxw); lh = int(f.size * gap)
    for ln in lines:
        if anchor_center: d.text((W // 2, y), ln, font=f, fill=fill, anchor="ma")
        else: d.text((x, y), ln, font=f, fill=fill)
        y += lh
    return y

def pillbox(c, cx, cy, text, fill, fg, size=34, weight=800, emoji=None):
    f = font("sans", size, weight); d = ImageDraw.Draw(c)
    tw = d.textlength(text, font=f); ew = size + 12 if emoji else 0
    w, h = int(tw + ew + 60), int(size * 1.9)
    lay = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle((0, 0, w - 1, h - 1), h // 2, fill=fill)
    ld.text((30, h // 2), text, font=f, fill=fg, anchor="lm")
    if emoji: lay.alpha_composite(emoji_img(emoji, size), (int(30 + tw + 12), int(h / 2 - size / 2)))
    c.alpha_composite(lay, (int(cx - w / 2), int(cy - h / 2)))

def sticker(c, ch, cx, cy, size, angle=0):
    place(c, shadowed(outlined(emoji_img(ch, size), 9)), cx, cy, angle)

SHOW_SWIPE = True

def footer(c, t, i, n, handle):
    T(c, (90, H - 70), "@" + handle, font("sans", 30, 700), t["sub"], "lm")
    d = ImageDraw.Draw(c); x0 = W // 2 - (n - 1) * 13
    for k in range(n):
        r = 7 if k == i else 5
        d.ellipse((x0 + 26 * k - r, H - 70 - r, x0 + 26 * k + r, H - 70 + r),
                  fill=t["accent"] if k == i else t["sub"])
    if i < n - 1 and SHOW_SWIPE:
        pillbox(c, W - 175, H - 70, "swipe", t["accent"], INK, 28, 800, "👉")

def title(c, t, y, text, size=88, color=None, center=True, maxw=900):
    f = font(t["title"], size, t["tw"])
    return block(c, 90, y, text, f, color or t["fg"], maxw, 1.12, center)

def kicker(c, t, y, text):
    pillbox(c, W // 2, y, text.upper(), t["accent2"], INK if t["bg"] == CREAM else (255, 255, 255), 28, 800)

def card(c, t, box, radius=36):
    x0, y0, x1, y1 = box
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((x0 + 8, y0 + 12, x1 + 8, y1 + 12), radius, fill=(0, 0, 0, 60))
    c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    ImageDraw.Draw(c).rounded_rectangle(box, radius, fill=t["card"])

def harrow(c, p0, p1, color, width=12, head=34):
    d = ImageDraw.Draw(c); d.line((p0, p1), fill=color, width=width)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    a1 = (p1[0] - head * math.cos(ang - 0.45), p1[1] - head * math.sin(ang - 0.45))
    a2 = (p1[0] - head * math.cos(ang + 0.45), p1[1] - head * math.sin(ang + 0.45))
    tip = (p1[0] + 6 * math.cos(ang), p1[1] + 6 * math.sin(ang))
    d.polygon([tip, a1, a2], fill=color)

# ---------------- cube drawings ----------------
def face2d(c, cx, cy, size, cols="GGGGGGGGG", hl=None, glow=YELLOW):
    """Front view of one 3x3 face. hl = ('col',2) / ('row',0) / None"""
    d = ImageDraw.Draw(c); x0, y0 = cx - size / 2, cy - size / 2
    d.rounded_rectangle((x0, y0, x0 + size, y0 + size), size * 0.08, fill=GAP)
    g = size * 0.035; s = (size - 4 * g) / 3
    for i in range(3):
        for j in range(3):
            x = x0 + g + j * (s + g); y = y0 + g + i * (s + g)
            on = hl and ((hl[0] == "col" and hl[1] == j) or (hl[0] == "row" and hl[1] == i))
            if on: d.rounded_rectangle((x - 7, y - 7, x + s + 7, y + s + 7), s * 0.22, fill=glow)
            d.rounded_rectangle((x, y, x + s, y + s), s * 0.18, fill=CUBE[cols[3 * i + j]])
    return x0, y0, s, g

def iso_cube(size, top, right, left, twist=0):
    """Isometric cube image (RGBA). faces: 9-char strings."""
    S = size * 2; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    a = S * 0.40
    r = (math.cos(math.radians(30)) * a, -math.sin(math.radians(30)) * a); l = (-r[0], r[1]); dn = (0, a)
    C = (S / 2, S / 2)
    def P(o, *vs):
        x, y = o
        for k, v in vs: x += k * v[0]; y += k * v[1]
        return (x, y)
    def face(o, e1, e2, cols):
        d.polygon([o, P(o, (1, e1)), P(o, (1, e1), (1, e2)), P(o, (1, e2))], fill=GAP)
        for i in range(3):
            for j in range(3):
                p0 = P(o, (i / 3, e1), (j / 3, e2))
                pts = [p0, P(p0, (1 / 3, e1)), P(p0, (1 / 3, e1), (1 / 3, e2)), P(p0, (1 / 3, e2))]
                mx = sum(p[0] for p in pts) / 4; my = sum(p[1] for p in pts) / 4
                d.polygon([(mx + (x - mx) * 0.82, my + (y - my) * 0.82) for x, y in pts], fill=CUBE[cols[3 * j + i]])
    face(C, r, l, top)
    face(C, r, dn, right)
    face(C, l, dn, left)
    im = im.crop(im.getbbox())
    return im.resize((size, int(size * im.height / im.width)), Image.LANCZOS)

# ---------------- math drawings ----------------
def digit_tiles(c, cx, cy, items, size=150, gap=18):
    """items: list of (text, fill, fg) tiles centred on cx."""
    f = font("sans", int(size * 0.62), 900); d = ImageDraw.Draw(c)
    ws = [max(size, int(d.textlength(tx, font=f) + 50)) for tx, _, _ in items]
    total = sum(ws) + gap * (len(items) - 1); x = cx - total / 2
    for (tx, fill, fg), w in zip(items, ws):
        if fill is None:
            d.text((x + w / 2, cy), tx, font=f, fill=fg, anchor="mm")
        else:
            d.rounded_rectangle((x, cy - size / 2, x + w, cy + size / 2), size * 0.2, fill=fill)
            d.text((x + w / 2, cy + 4), tx, font=f, fill=fg, anchor="mm")
        x += w + gap

def save_all(slides, outdir):
    os.makedirs(outdir, exist_ok=True); paths = []
    for k, s in enumerate(slides):
        p = os.path.join(outdir, f"{k + 1:02d}.png"); s.convert("RGB").save(p); paths.append(p)
    return paths

def contact(paths, out, cols=3):
    th = [Image.open(p).resize((360, 450)) for p in paths]
    rows = math.ceil(len(th) / cols)
    sheet = Image.new("RGB", (cols * 380 + 20, rows * 470 + 20), (230, 230, 230))
    for k, im in enumerate(th): sheet.paste(im, (20 + (k % cols) * 380, 20 + (k // cols) * 470))
    sheet.save(out)
