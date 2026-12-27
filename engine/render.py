"""French For Real — carousel renderer v2 (navy, with stickers & doodles).
Usage: python3 render2.py post.json OUTDIR
"""
import json, sys, os, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1350
NAVY = (27, 42, 74); NAVY2 = (38, 56, 95); CREAM = (246, 240, 228)
RED = (210, 52, 58); CORAL = (240, 110, 110); YELLOW = (244, 196, 80)
MUTED = (170, 180, 200)
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"

_cache = {}
def font(kind, size, weight=400):
    key = (kind, size, weight)
    if key in _cache: return _cache[key]
    fn = {"serif": "PlayfairDisplay.ttf", "sans": "Inter.ttf", "hand": "Caveat.ttf"}[kind]
    f = ImageFont.truetype(os.path.join(FD, fn), size)
    try:
        vals = []
        for a in f.get_variation_axes():
            n = a.get("name", b""); n = n.decode() if isinstance(n, bytes) else n
            if "eight" in n: vals.append(weight)
            elif "ptical" in n: vals.append(min(max(size / 2, a["minimum"]), a["maximum"]))
            else: vals.append(a["default"])
        f.set_variation_by_axes(vals)
    except Exception: pass
    _cache[key] = f
    return f

def wrap(d, text, f, maxw):
    out = []
    for para in text.split("\n"):
        line = ""
        for w in para.split(" "):
            t = (line + " " + w).strip()
            if d.textlength(t, font=f) <= maxw: line = t
            else:
                if line: out.append(line)
                line = w
        out.append(line)
    return out

# ---------- decorative primitives (all drawn on RGBA layers then pasted) ----------
def emoji_img(ch, size):
    f = ImageFont.truetype(EMOJI, 109)
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10, 10), ch, font=f, embedded_color=True)
    im = im.crop(im.getbbox())
    s = size / max(im.size)
    return im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)

def outlined(im, border=10, color=(255, 255, 255, 255)):
    pad = border + 4
    big = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    big.paste(im, (pad, pad), im)
    a = big.split()[3].filter(ImageFilter.MaxFilter(border * 2 + 1))
    out = Image.new("RGBA", big.size, color); out.putalpha(a)
    out.alpha_composite(big)
    return out

def shadowed(im, off=(8, 10), blur=10, alpha=90):
    pad = blur * 2 + max(off)
    base = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, alpha)); sh.putalpha(im.split()[3].point(lambda v: v * alpha // 255))
    base.paste(sh, (pad + off[0], pad + off[1]), sh)
    base = base.filter(ImageFilter.GaussianBlur(blur))
    base.alpha_composite(im, (pad, pad))
    return base

def place(canvas, im, cx, cy, angle=0):
    if angle: im = im.rotate(angle, resample=Image.BICUBIC, expand=True)
    canvas.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

def pill(text, fill, fg, size=34, emoji=None, padx=30, pady=16, radius=None, weight=800):
    f = font("sans", size, weight)
    d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    tw = d0.textlength(text, font=f)
    em = emoji_img(emoji, int(size * 1.25)) if emoji else None
    ew = (em.width + 14) if em else 0
    w = int(tw + ew + 2 * padx); h = int(size * 1.25 + 2 * pady)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=radius if radius is not None else h // 2, fill=fill)
    x = padx
    if em: im.alpha_composite(em, (x, (h - em.height) // 2)); x += ew
    d.text((x, (h - size * 1.2) / 2), text, font=f, fill=fg)
    return shadowed(im, off=(5, 7), blur=6, alpha=110)

def stamp(text, color, size=46):
    f = font("sans", size, 900)
    d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    tw = d0.textlength(text, font=f)
    w, h = int(tw + 60), int(size * 1.6)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((3, 3, w - 4, h - 4), radius=14, outline=color, width=7)
    d.text((30, (h - size * 1.2) / 2), text, font=f, fill=color)
    return im

def emoji_sticker(ch, size):
    return shadowed(outlined(emoji_img(ch, size), border=9), off=(6, 8), blur=8, alpha=100)

def bubble(lines, sub, fill, fg, subfg, maxw, tail="left", size=46, emoji=None):
    f = font("sans", size, 600); fs = font("sans", 34, 400)
    d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    L = wrap(d0, lines, f, maxw - 70); S = wrap(d0, sub, fs, maxw - 70) if sub else []
    tw = max([d0.textlength(l, font=f) for l in L] + [d0.textlength(s, font=fs) for s in S])
    ew = int(size * 1.2) + 14 if emoji else 0
    w = int(tw + 70 + ew); h = int(len(L) * size * 1.25 + len(S) * 44 + 56 + (10 if S else 0))
    im = Image.new("RGBA", (w + 30, h + 30), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    ox = 15 if tail == "left" else 0
    d.rounded_rectangle((ox, 0, ox + w, h), radius=38, fill=fill)
    if tail == "left": d.polygon([(ox + 20, h - 40), (0, h + 22), (ox + 70, h - 8)], fill=fill)
    else: d.polygon([(ox + w - 20, h - 40), (ox + w + 15, h + 22), (ox + w - 70, h - 8)], fill=fill)
    y = 28
    for l in L: d.text((ox + 35, y), l, font=f, fill=fg); last = (ox + 35 + d.textlength(l, font=f), y); y += size * 1.25
    y += 6
    for s in S: d.text((ox + 35, y), s, font=fs, fill=subfg); y += 44
    if emoji:
        e = emoji_img(emoji, int(size * 1.15)); im.alpha_composite(e, (int(last[0] + 12), int(last[1] + 2)))
    return shadowed(im, off=(6, 8), blur=8, alpha=90)

def arrow(d, pts, color, width=6, head=24):
    # smooth quadratic curve through 3 points + arrowhead at the end
    (x0, y0), (cx, cy), (x1, y1) = pts
    path = [((1 - t) ** 2 * x0 + 2 * (1 - t) * t * cx + t * t * x1, (1 - t) ** 2 * y0 + 2 * (1 - t) * t * cy + t * t * y1)
            for t in [i / 40 for i in range(41)]]
    d.line(path, fill=color, width=width, joint="curve")
    ang = math.atan2(y1 - path[-4][1], x1 - path[-4][0])
    for s in (-1, 1):
        a = ang + math.pi - s * 0.45
        d.line([(x1, y1), (x1 + head * math.cos(a), y1 + head * math.sin(a))], fill=color, width=width)

def background():
    im = Image.new("RGBA", (W, H), NAVY + (255,))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for y in range(40, H, 54):
        for x in range(40, W, 54):
            d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(246, 240, 228, 16))
    d.text((W - 380, H - 640), "\u201d", font=font("serif", 640, 900), fill=(246, 240, 228, 10))
    im.alpha_composite(lay)
    return im

SHOW_SWIPE = True

def footer(c, i, n, handle):
    d = ImageDraw.Draw(c)
    d.text((80, H - 96), "@" + handle, font=font("sans", 30, 600), fill=MUTED)
    r, g = 7, 26; x0 = W - 80 - (n - 1) * g
    for k in range(n):
        d.ellipse((x0 + k * g - r, H - 80 - r, x0 + k * g + r, H - 80 + r), fill=CORAL if k == i else (90, 105, 135))
    if i < n - 1 and SHOW_SWIPE:
        place(c, pill("swipe", CREAM, NAVY, size=28, emoji="👉"), W / 2, H - 78, 0)

def text_block(c, txt, x, y, f, color, maxw, gap=1.25):
    d = ImageDraw.Draw(c)
    for ln in wrap(d, txt, f, maxw):
        d.text((x, y), ln, font=f, fill=color); y += int(f.size * gap)
    return y

# ---------- slide layouts ----------
X = 90; MAXW = W - 2 * X

def s_cover(c, sl):
    d = ImageDraw.Draw(c)
    place(c, pill(sl["kicker"], RED, CREAM, size=34, emoji="🇫🇷"), 330, 250, 4)
    place(c, emoji_sticker(sl.get("emoji", "🙅"), 210), 860, 300, -10)
    y = 400
    ft = font("serif", 118, 900)
    lines = wrap(d, sl["title"], ft, MAXW)
    y = text_block(c, sl["title"], X, y, ft, CREAM, MAXW, 1.1)
    d.rounded_rectangle((X, y + 4, X + d.textlength(lines[-1], font=ft), y + 20), radius=8, fill=CORAL)
    y += 80
    y = text_block(c, sl["sub"], X, y, font("sans", 50, 500), MUTED, MAXW - 40, 1.3)
    place(c, pill(sl.get("sticker", "nobody says this"), YELLOW, NAVY, size=34, emoji="🤫"), 760, y + 110, -6)

def s_textbook(c, sl):
    d = ImageDraw.Draw(c)
    place(c, pill(sl["kicker"], NAVY2, CREAM, size=32, emoji="📚"), 290, 250, -3)
    f = font("serif", 112, 900); y = 360
    lines = wrap(d, sl["big"], f, MAXW)
    for ln in lines:
        d.text((X, y), ln, font=f, fill=CREAM)
        tw = d.textlength(ln, font=f)
        d.line([(X - 10, y + 78), (X + tw + 10, y + 62)], fill=RED, width=12)  # strike-through
        y += 125
    y = text_block(c, sl["meaning"], X, y + 10, font("sans", 44, 600), CORAL, MAXW)
    place(c, stamp(sl.get("stamp", "TOO FORMAL"), RED), 790, 300, 12)
    y += 50
    for p in sl["body"]: y = text_block(c, p, X, y, font("sans", 52, 400), CREAM, MAXW, 1.3) + 30
    place(c, emoji_sticker("😬", 150), 900, min(y + 120, 1060), 12)

def s_real(c, sl):
    d = ImageDraw.Draw(c)
    place(c, pill(sl["kicker"], RED, CREAM, size=32, emoji="🗣️"), 330, 250, 3)
    f = font("serif", 150, 900); y = 350
    tw = d.textlength(sl["big"], font=f)
    d.rounded_rectangle((X - 16, y + 95, X + tw + 16, y + 165), radius=12, fill=(210, 52, 58, 255))  # marker highlight
    d.text((X, y), sl["big"], font=f, fill=CREAM)
    y += 205
    d.text((X + 10, y), sl["phon"], font=font("hand", 72, 700), fill=YELLOW)
    y += 130
    for k, p in enumerate(sl["body"]):
        n = font("sans", 40, 900)
        d.ellipse((X, y + 2, X + 60, y + 62), fill=CORAL)
        d.text((X + 30 - d.textlength(str(k + 1), font=n) / 2, y + 8), str(k + 1), font=n, fill=NAVY)
        y = text_block(c, p, X + 85, y, font("sans", 48, 400), CREAM, MAXW - 85, 1.3) + 30
    place(c, emoji_sticker(sl.get("emoji", "✅"), 150), 900, 260, 10)

def s_example(c, sl):
    d = ImageDraw.Draw(c)
    place(c, pill(sl["kicker"], YELLOW, NAVY, size=32, emoji="☕"), 280, 220, -3)
    y = text_block(c, sl["title"], X, 300, font("serif", 84, 900), CREAM, MAXW, 1.1) + 40
    (q, qe), (a, ae) = sl["lines"]
    b1 = bubble(q, qe, CREAM, NAVY, (110, 116, 130), 760, "left")
    c.alpha_composite(b1, (X - 20, y)); y += b1.height + 20
    b2 = bubble(a, ae, RED, CREAM, (255, 215, 215), 820, "right")
    c.alpha_composite(b2, (W - X - b2.width + 20, y)); y += b2.height + 40
    if sl.get("note"):
        d.text((X, y), sl["note"], font=font("hand", 56, 700), fill=YELLOW)

def s_bonus(c, sl):
    d = ImageDraw.Draw(c)
    place(c, pill(sl["kicker"], YELLOW, NAVY, size=32, emoji="🎁"), 250, 250, -4)
    place(c, emoji_sticker("📱", 170), 880, 300, 12)
    y = 360
    d.text((X, y), sl["big"], font=font("serif", 140, 900), fill=CREAM); y += 180
    d.text((X + 10, y), sl["phon"], font=font("hand", 64, 700), fill=YELLOW); y += 110
    b = bubble(sl["sms"], None, (52, 120, 246), (255, 255, 255), None, 600, "right", size=52, emoji=sl.get("sms_emoji"))
    c.alpha_composite(b, (W - X - b.width + 20, y)); y += b.height + 40
    for p in sl["body"]: y = text_block(c, p, X, y, font("sans", 46, 400), CREAM, MAXW, 1.3) + 24

def s_cta(c, sl):
    d = ImageDraw.Draw(c)
    place(c, emoji_sticker("🥐", 170), 180, 250, -14)
    place(c, emoji_sticker("🔖", 150), 900, 290, 12)
    f = font("serif", 104, 900); y = 380
    for ln in wrap(d, sl["title"], f, MAXW):
        d.text(((W - d.textlength(ln, font=f)) / 2, y), ln, font=f, fill=CREAM); y += 118
    y += 40
    place(c, pill("SAVE IT for your trip", RED, CREAM, size=38, emoji="✈️"), W / 2, y + 40, -2); y += 130
    place(c, pill("FOLLOW for 1 phrase a day", CREAM, NAVY, size=38, emoji="🇫🇷"), W / 2, y + 40, 2); y += 140
    b = bubble(sl["question"], None, YELLOW, NAVY, None, 860, "left", size=46, emoji=sl.get("q_emoji"))
    c.alpha_composite(b, (int((W - b.width) / 2), y))

LAYOUT = {"cover": s_cover, "textbook": s_textbook, "real": s_real, "example": s_example, "bonus": s_bonus, "cta": s_cta}

def build(spec, outdir):
    os.makedirs(outdir, exist_ok=True)
    n = len(spec["slides"]); paths = []
    for i, sl in enumerate(spec["slides"]):
        c = background()
        LAYOUT[sl["type"]](c, sl)
        footer(c, i, n, spec["handle"])
        p = os.path.join(outdir, f"{i+1:02d}.png"); c.convert("RGB").save(p); paths.append(p)
    return paths

def contact(paths, out, cols=3):
    tw, th, g = 432, 540, 24
    rows = (len(paths) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw + (cols + 1) * g, rows * th + (rows + 1) * g), (60, 60, 60))
    for k, p in enumerate(paths):
        sheet.paste(Image.open(p).resize((tw, th), Image.LANCZOS), (g + (k % cols) * (tw + g), g + (k // cols) * (th + g)))
    sheet.save(out)

if __name__ == "__main__":
    # optional 3rd arg "--reel": hide the "swipe" pill (slides meant for a video Reel)
    if "--reel" in sys.argv[3:]:
        SHOW_SWIPE = False
    spec = json.load(open(sys.argv[1]))
    paths = build(spec, sys.argv[2])
    contact(paths, sys.argv[2] + "_apercu.png")
