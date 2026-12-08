"""Render video 09's animated overlays as RGBA PNG sequences, one folder per scene.

Usage: python anim.py <asset dir with font/> <out dir>
Each frame is a 1080x700 band composited at the top of the 1080x1920 frame.
Times are scene-local seconds after the final cut's trims, from faster-whisper word stamps.
"""

import math
import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

FPS = 24
W, H = 1080, 1440
ASSETS = Path(sys.argv[1])
OUT = Path(sys.argv[2])
INTER = str(ASSETS / "font/Inter.ttf")
MARKER = str(ASSETS / "font/PermanentMarker-Regular.ttf")

GREEN, AMBER, RED = (86, 204, 128), (255, 190, 60), (236, 72, 60)
INK = (24, 22, 20, 255)
NOTE = (255, 214, 64, 255)
DARK = (16, 16, 20, 200)

PILL_Y, METER_Y = 192, 286


def inter(size, wght=700):
    f = ImageFont.truetype(INTER, size)
    try:
        f.set_variation_by_axes([14, wght])
    except Exception:
        pass
    return f


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease_out_back(x, s=1.70158):
    x = clamp(x) - 1
    return 1 + (s + 1) * x**3 + s * x**2


def ease_out_cubic(x):
    return 1 - (1 - clamp(x)) ** 3


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(len(a)))


def ramp(t):
    """Green to amber to red as t goes 0 to 1."""
    return lerp(GREEN, AMBER, t / 0.5) if t < 0.5 else lerp(AMBER, RED, (t - 0.5) / 0.5)


def shadowed(img, blur=10, offset=(0, 8), alpha=110):
    pad = blur * 3
    out = Image.new("RGBA", (img.width + 2 * pad, img.height + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("RGBA", img.size, (0, 0, 0, alpha))
    sh.putalpha(img.getchannel("A").point(lambda v: v * alpha // 255))
    out.alpha_composite(sh, (pad + offset[0], pad + offset[1]))
    out = out.filter(ImageFilter.GaussianBlur(blur))
    out.alpha_composite(img, (pad, pad))
    return out


def pill(text, font, bg=DARK, fg=(255, 255, 255, 255), padx=44, pady=26, min_w=0):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    l, t, r, b = d.textbbox((0, 0), text, font=font)
    w, h = max((r - l) + 2 * padx, min_w), (b - t) + 2 * pady
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    dr = ImageDraw.Draw(img)
    dr.rounded_rectangle([0, 0, w - 1, h - 1], radius=h // 2, fill=bg)
    dr.text(((w - (r - l)) // 2 - l, pady - t), text, font=font, fill=fg)
    return shadowed(img)


def note(lines, size=78, w=None, pad=34):
    f = ImageFont.truetype(MARKER, size)
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    boxes = [d.textbbox((0, 0), ln, font=f) for ln in lines]
    lh = int(size * 1.18)
    tw = max(b[2] - b[0] for b in boxes)
    w = w or tw + 2 * pad
    h = lh * len(lines) + 2 * pad
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    dr = ImageDraw.Draw(img)
    dr.rectangle([0, 0, w - 1, h - 1], fill=NOTE)
    dr.rectangle([0, 0, w - 1, 18], fill=(240, 196, 48, 255))  # glue strip
    for i, (ln, b) in enumerate(zip(lines, boxes)):
        dr.text(((w - (b[2] - b[0])) // 2 - b[0], pad + i * lh - b[1] + (lh - (b[3] - b[1])) // 2), ln, font=f, fill=INK)
    return shadowed(img, blur=12, offset=(4, 12), alpha=130)


def stamp(text):
    f = inter(120, 900)
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    l, t, r, b = d.textbbox((0, 0), text, font=f)
    w, h = (r - l) + 80, (b - t) + 50
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    dr = ImageDraw.Draw(img)
    red = (226, 44, 44, 235)
    dr.rounded_rectangle([5, 5, w - 6, h - 6], radius=18, outline=red, width=10)
    dr.text((40 - l, 25 - t), text, font=f, fill=red)
    # ink speckle so it reads as a rubber stamp, fixed seed for identical renders
    rng = random.Random(9)
    px = img.load()
    for _ in range(int(w * h * 0.05)):
        x, y = rng.randrange(w), rng.randrange(h)
        if px[x, y][3]:
            px[x, y] = (0, 0, 0, 0)
    return img


CELLS, CW, CG, CH = 20, 30, 7, 30


def meter(fill, colors=None, dropped=None, t_rel=None, blink=1.0):
    """Segmented bar. fill 0..1; dropped maps cell -> seconds since it fell."""
    track_w = CELLS * (CW + CG) - CG + 36
    img = Image.new("RGBA", (track_w, CH + 28 + 400), (0, 0, 0, 0))
    dr = ImageDraw.Draw(img)
    dr.rounded_rectangle([0, 0, track_w - 1, CH + 27], radius=(CH + 28) // 2, fill=(16, 16, 20, 170))
    lit = fill * CELLS
    for i in range(CELLS):
        a = clamp(lit - i)
        if a <= 0:
            continue
        col = colors[i] if colors else ramp(i / (CELLS - 1))
        x, y = 18 + i * (CW + CG), 14
        rot, alpha = 0, a * blink
        if dropped and i in dropped:
            dt = dropped[i]
            y += int(0.5 * 2600 * dt * dt)
            rot = (17 * (i % 5) - 34) * dt * 2
            alpha *= clamp(1 - dt / 0.7)
            if alpha <= 0:
                continue
        cell = Image.new("RGBA", (CW, CH), col + (int(255 * alpha),))
        if rot:
            cell = cell.rotate(rot, expand=True, resample=Image.BICUBIC)
        img.alpha_composite(cell, (x - (cell.width - CW) // 2, y - (cell.height - CH) // 2))
    return img


def place(canvas, sprite, cx, cy, scale=1.0, rot=0.0, alpha=1.0, anchor_top=False):
    if alpha <= 0.01 or scale <= 0.01:
        return
    s = sprite
    if scale != 1.0:
        s = s.resize((max(1, int(s.width * scale)), max(1, int(s.height * scale))), Image.LANCZOS)
    if rot:
        s = s.rotate(rot, expand=True, resample=Image.BICUBIC)
    if alpha < 1:
        s = s.copy()
        s.putalpha(s.getchannel("A").point(lambda v: int(v * alpha)))
    y = int(cy) if anchor_top else int(cy - s.height / 2)
    canvas.alpha_composite(s, (int(cx - s.width / 2), y)) if 0 <= y else canvas.alpha_composite(
        s.crop((0, -y, s.width, s.height)), (int(cx - s.width / 2), 0))


def pop(canvas, sprite, t, t_in, t_out, cx=W // 2, cy=PILL_Y, rot=0.0, s0=0.82):
    if t < t_in or t > t_out + 0.2:
        return
    k = ease_out_back((t - t_in) / 0.24)
    alpha = clamp((t - t_in) / 0.12) * clamp((t_out + 0.2 - t) / 0.2)
    place(canvas, sprite, cx, cy, s0 + (1 - s0) * k, rot, alpha)


def slap(canvas, sprite, t, t_in, t_out, cx=W // 2, cy=PILL_Y + 30, rot=-4.0):
    """Sticky note slapped on: drops from 1.35x with a small overshoot."""
    if t < t_in or t > t_out + 0.2:
        return
    x = clamp((t - t_in) / 0.2)
    sc = 1.35 - 0.35 * ease_out_back(x, 2.4)
    alpha = clamp((t - t_in) / 0.08) * clamp((t_out + 0.2 - t) / 0.2)
    place(canvas, sprite, cx, cy, sc, rot * (0.4 + 0.6 * x), alpha)


# ---------- sprites ----------
SP = {
    "fired": stamp("FIRED"),
    "heph": pill("Heph  ·  my AI manager", inter(64)),
    "full": pill("head: FULL", inter(64), bg=(200, 44, 44, 225)),
    "window": pill("context window", inter(72)),
    "rot": pill("context rot", inter(72), bg=(200, 44, 44, 225)),
    "start": note(["START HERE"], size=92),
}


def sparkle_pill(text, font, bg):
    """Pill with a drawn four-point sparkle (Inter has no U+2726 glyph)."""
    base = pill(text + "      ", font, bg=bg)
    dr = ImageDraw.Draw(base)
    cx, cy, r = base.width - 30 - 44 - 26, base.height // 2 - 4, 24
    pts = []
    for k in range(8):
        ang = math.pi / 4 * k - math.pi / 2
        rad = r if k % 2 == 0 else r * 0.32
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    dr.polygon(pts, fill=(255, 236, 140, 255))
    return base


SP["fresh"] = sparkle_pill("fresh Heph", inter(64), (36, 120, 84, 225))
COUNTER_FONT = inter(72)
COUNTER_W = pill("300,000 tokens", COUNTER_FONT).width - 60 + 40
Q1, Q2 = ["What", "would", "your", "AI"], ["write", "on", "its", "note?"]
QFONT = ImageFont.truetype(MARKER, 74)
rng = random.Random(4)
DROP_AT = {i: 7.78 + 0.05 + rng.random() * 0.8 for i in range(CELLS)}


def counter(n):
    return pill(f"{n:,} tokens", COUNTER_FONT, min_w=COUNTER_W)


def question(t, t0, word_times):
    """Sticky note whose words pop in on their spoken times."""
    lines = [" ".join(Q1), " ".join(Q2)]
    base = note(lines, size=74)
    img = Image.new("RGBA", base.size, (0, 0, 0, 0))
    # redraw the note blank, then words one by one
    blank = note([" " * 12, " " * 12], size=74, w=base.width - 2 * 36)
    blank = blank.resize(base.size) if blank.size != base.size else blank
    img.alpha_composite(blank)
    dr = ImageDraw.Draw(img)
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    lh = int(74 * 1.18)
    pad = 34 + 36  # note padding + shadow pad
    for li, words in enumerate((Q1, Q2)):
        full = " ".join(words)
        l, tt, r, b = d.textbbox((0, 0), full, font=QFONT)
        x = (img.width - (r - l)) // 2 - l
        y = pad + li * lh - tt + (lh - (b - tt)) // 2
        for wi, w in enumerate(words):
            idx = li * 4 + wi
            if t >= word_times[idx]:
                a = clamp((t - word_times[idx]) / 0.1)
                dr.text((x, y), w, font=QFONT, fill=(24, 22, 20, int(255 * a)))
            x += d.textlength(w + " ", font=QFONT)
    return img


# ---------- scenes ----------
def s1(t, c):
    if 1.68 <= t <= 3.15:
        x = clamp((t - 1.68) / 0.12)
        sc = 2.2 - 1.2 * (x * x)
        sh = math.sin((t - 1.80) * 90) * 10 * clamp(1 - (t - 1.80) / 0.25) if t > 1.80 else 0
        alpha = clamp((t - 1.68) / 0.05) * clamp((3.15 - t) / 0.15)
        place(c, SP["fired"], W // 2 + sh, PILL_Y + 10, sc, -8, alpha)
    pop(c, SP["heph"], t, 3.20, 4.70)
    if t >= 7.30:
        pop(c, SP["full"], t, 7.30, 10.4)
        blink = 0.55 + 0.45 * (0.5 + 0.5 * math.cos((t - 7.6) * 2 * math.pi * 2.2)) if t > 7.6 else 1
        m = meter(1.0, colors=[RED] * CELLS, blink=blink)
        a = clamp((t - 7.42) / 0.15)
        place(c, m, W // 2, METER_Y + 4, 1.0, 0, a, anchor_top=True)


def s2(t, c):
    pop(c, SP["window"], t, 2.36, 7.70)
    pop(c, SP["rot"], t, 7.78, 10.0, s0=1.12)
    if t >= 2.6:
        fill = ease_out_cubic((t - 3.62) / (5.70 - 3.62)) if t >= 3.62 else 0.0
        dropped = {i: t - DROP_AT[i] for i in range(CELLS) if t >= DROP_AT[i]}
        m = meter(fill, dropped=dropped)
        place(c, m, W // 2, METER_Y, 1.0, 0, clamp((t - 2.6) / 0.15), anchor_top=True)


def s3(t, c):
    if 1.55 <= t <= 4.6:
        n = int(round(300_000 * ease_out_cubic((t - 1.66) / (3.02 - 1.66)) / 1000) * 1000) if t > 1.66 else 0
        sp = counter(n)
        glow = 1.0 + 0.06 * math.sin(clamp((t - 3.02) / 0.3) * math.pi)
        place(c, sp, W // 2, PILL_Y, glow * (0.82 + 0.18 * ease_out_back((t - 1.55) / 0.24)), 0,
              clamp((t - 1.55) / 0.12) * clamp((4.6 - t) / 0.2))
    slap(c, SP["start"], t, 5.02, 8.70)


def s4(t, c):
    pop(c, SP["fresh"], t, 1.00, 2.60)
    slap(c, SP["start"], t, 1.85, 4.70, rot=3.0)
    if t >= 6.60:
        wt = [6.84, 7.32, 7.44, 7.62, 7.86, 8.22, 8.42, 8.54]
        q = question(t, 6.6, wt)
        x = clamp((t - 6.60) / 0.2)
        place(c, q, W // 2, PILL_Y + 70, 1.3 - 0.3 * ease_out_back(x, 2.4), -2.5 * (0.4 + 0.6 * x),
              clamp((t - 6.60) / 0.08))



# ---------- word-by-word captions (Vids "Word emphasis" idea, rendered here) ----------
# (word, start, end) per scene in cut-local seconds, from faster-whisper; spellings fixed by hand.
WORDS = {
    "s1": "Every 0.00 0.70|few 0.70 0.96|hours, 0.96 1.26|I 1.26 1.68|fire 1.68 1.86|my 1.86 2.14|AI 2.14 2.38|manager, 2.38 2.88|Heph. 3.20 3.42|Not 4.64 5.06|because 5.06 5.32|he's 5.32 5.54|bad 5.54 5.72|at 5.72 5.88|his 5.88 6.00|job... 6.00 6.26|because 6.84 7.12|his 7.12 7.30|head 7.30 7.52|is 7.52 7.64|full. 7.64 7.90",
    "s2": "An 0.00 0.22|AI 0.22 0.40|can 0.40 0.66|only 0.66 0.78|hold 0.78 1.06|so 1.06 1.28|much 1.28 1.48|at 1.48 1.62|once. 1.62 1.80|That's 2.18 2.28|its 2.28 2.36|context 2.36 2.64|window. 2.64 3.08|And 3.62 3.90|the 3.90 4.00|fuller 4.00 4.20|it 4.20 4.46|gets, 4.46 4.64|the 4.94 5.02|worse 5.02 5.20|it 5.20 5.38|remembers. 5.38 5.70|Anthropic 7.00 7.26|calls 7.26 7.50|that 7.50 7.78|context 7.78 8.54|rot. 8.54 8.86",
    "s3": "So 0.60 1.16|once 1.16 1.36|Heph 1.36 1.66|passes 1.66 2.12|300,000 2.12 3.02|tokens, 3.02 3.30|he 3.84 3.90|writes 3.90 4.12|one 4.12 4.40|note 4.40 4.66|called 4.66 5.02|START 5.02 5.36|HERE. 5.36 5.70|Then 6.08 6.62|a 6.62 6.70|fresh 6.70 6.92|copy 6.92 7.22|of 7.22 7.46|him 7.46 7.60|reads 7.60 7.84|it 7.84 8.06|and 8.06 8.30|takes 8.30 8.50|over. 8.50 8.82",
    "s4": "The 0.34 0.86|new 0.86 1.00|Heph 1.00 1.28|reads 1.28 1.52|that 1.52 1.78|one 1.78 1.98|note 1.98 2.26|and 2.26 2.90|picks 2.90 3.14|up 3.14 3.38|where 3.38 3.78|the 3.78 3.92|old 3.92 4.06|one 4.06 4.24|stopped. 4.24 4.56|So... 5.90 6.42",
}
CAP_Y = 1290
CAP_FONT = inter(62, 800)


def phrases(name):
    words = [(w.split()[0], float(w.split()[1]), float(w.split()[2])) for w in WORDS[name].split("|")]
    out, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) == 5 or (w[0][-1] in ".,?" and len(cur) > 1) or w[0].endswith("..."):
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    return out


PHRASES = {k: phrases(k) for k in WORDS}


def captions(name, t, c):
    phs = PHRASES[name]
    for k, ph in enumerate(phs):
        t0 = ph[0][1] - 0.05
        t1 = ph[-1][2] + 0.25
        if k + 1 < len(phs):
            t1 = min(t1, phs[k + 1][0][1] - 0.07)
        if not (t0 <= t <= t1):
            continue
        d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
        sp = d.textlength(" ", font=CAP_FONT)
        widths = [d.textlength(w, font=CAP_FONT) for w, _, _ in ph]
        tw = sum(widths) + sp * (len(ph) - 1)
        l, tt, r, b = d.textbbox((0, 0), "Hg", font=CAP_FONT)
        padx, pady = 34, 20
        img = Image.new("RGBA", (int(tw + 2 * padx), (b - tt) + 2 * pady), (0, 0, 0, 0))
        dr = ImageDraw.Draw(img)
        dr.rounded_rectangle([0, 0, img.width - 1, img.height - 1], radius=22, fill=(16, 16, 20, 205))
        x = padx
        cur = max((j for j, (_, ws, _) in enumerate(ph) if ws - 0.03 <= t), default=-1)
        for j, ((w, ws, we), wd) in enumerate(zip(ph, widths)):
            col = (255, 214, 64, 255) if j == cur else ((255, 255, 255, 255) if j < cur else (255, 255, 255, 120))
            dr.text((x, pady - tt), w, font=CAP_FONT, fill=col)
            x += wd + sp
        a = clamp((t - t0) / 0.08) * clamp((t1 - t) / 0.08)
        place(c, shadowed(img, blur=8, offset=(0, 6), alpha=90), W // 2, CAP_Y, 1.0, 0, a)


SCENES = {"s1": (s1, 10.2), "s2": (s2, 9.8), "s3": (s3, 11.4), "s4": (s4, 10.8)}

if __name__ == "__main__":
    only = sys.argv[3:] or list(SCENES)
    for name in only:
        fn, dur = SCENES[name]
        d = OUT / name
        d.mkdir(parents=True, exist_ok=True)
        for i in range(int(round(dur * FPS))):
            c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            fn(i / FPS, c)
            captions(name, i / FPS, c)
            c.save(d / f"{i:04d}.png", compress_level=1)
        print(name, int(round(dur * FPS)), "frames")
