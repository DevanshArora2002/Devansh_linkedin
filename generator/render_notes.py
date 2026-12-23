#!/usr/bin/env python3
"""Render a JSON note spec into a handwritten-style study-notes PNG.

Usage: python3 generator/render_notes.py spec.json out.png

Spec format:
{
  "title": "VOLATILITY MODELS",          # goes in the purple cloud
  "tag": "DAY-12",                        # pink oval, top right
  "author": "By Devansh Arora",           # pink underlined line
  "banner": "GARCH (1,1)",                # boxed, highlighted heading
  "blocks": [
    {"type": "heading", "text": "Why it matters"},          # green, underlined
    {"type": "text",    "text": "plain paragraph"},
    {"type": "def",     "label": "DEFINITION", "text": "..."},  # yellow label
    {"type": "arrow",   "text": "bullet with an arrow"},
    {"type": "formula", "text": "σ²(t) = ω + α·ε²(t-1) + β·σ²(t-1)"},  # centred, blue
    {"type": "box",     "text": "key takeaway"},           # pink hand-drawn box
    {"type": "refs",    "items": ["Bollerslev, T. (1986). Generalized ARCH. J. Econometrics 31(3)."]}
  ]
}

Multi-page: {"pages": [spec1, spec2]} renders out-1.png, out-2.png
(the out path's stem gets -1, -2 appended).
"""
import json
import math
import os
import random
import sys

from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "..", "fonts")

S = 2                      # supersampling factor
W, H = 1200 * S, 1500 * S  # 4:5 portrait, LinkedIn feed friendly
MARGIN = 90 * S

INK = (28, 28, 34)
PURPLE = (124, 77, 230)
PINK = (226, 104, 150)
GREEN = (72, 196, 92)
AMBER = (240, 180, 40)
BLUE = (40, 90, 200)
HILITE = (246, 170, 214)


class FontChain:
    """Per-character fallback so Greek letters / math symbols always render."""

    def __init__(self, files, size):
        self.fonts = []
        for f in files:
            path = os.path.join(FONTS, f)
            cmap = set(TTFont(path).getBestCmap().keys())
            self.fonts.append((ImageFont.truetype(path, size), cmap))
        self.size = size

    def runs(self, text):
        out = []
        for ch in text:
            font = self.fonts[-1][0]
            for f, cmap in self.fonts:
                if ord(ch) in cmap or ch == " ":
                    font = f
                    break
            if out and out[-1][0] is font:
                out[-1][1] += ch
            else:
                out.append([font, ch])
        return out

    def width(self, text):
        return sum(f.getlength(t) for f, t in self.runs(text))


def chain(main, size):
    return FontChain([main, "Shantell.ttf", "DejaVuSans-Oblique.ttf"], size)


def draw_word(draw, x, y, word, fc, color, rng):
    """Draw a word with a small baseline wobble; return its width."""
    dy = rng.uniform(-1.6, 1.6) * S
    cx = x
    for font, t in fc.runs(word):
        draw.text((cx, y + dy), t, font=font, fill=color)
        cx += font.getlength(t)
    return cx - x


def wrap(text, fc, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if fc.width(trial) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_line_text(draw, x, y, line, fc, color, rng):
    space = fc.width(" ") * 1.05
    cx = x
    for w in line.split(" "):
        cx += draw_word(draw, cx, y, w, fc, color, rng) + space * rng.uniform(0.9, 1.2)
    return cx


def wobbly_line(draw, x0, y0, x1, y1, color, width, rng, amp=2.0):
    n = max(6, int(abs(x1 - x0) / (25 * S)) + 1)
    pts = []
    for i in range(n + 1):
        t = i / n
        pts.append((x0 + (x1 - x0) * t + rng.uniform(-1, 1) * S,
                    y0 + (y1 - y0) * t + rng.uniform(-amp, amp) * S * 0.6))
    draw.line(pts, fill=color, width=width, joint="curve")


def wobbly_rect(draw, box, color, width, rng):
    x0, y0, x1, y1 = box
    o = 6 * S
    wobbly_line(draw, x0 - o, y0, x1 + o * 0.5, y0 + rng.uniform(-2, 2) * S, color, width, rng)
    wobbly_line(draw, x1, y0 - o, x1 + rng.uniform(-2, 2) * S, y1 + o * 0.5, color, width, rng)
    wobbly_line(draw, x1 + o, y1, x0 - o * 0.5, y1 + rng.uniform(-2, 2) * S, color, width, rng)
    wobbly_line(draw, x0, y1 + o, x0 + rng.uniform(-2, 2) * S, y0 - o * 0.5, color, width, rng)


def cloud(img, cx, cy, rx, ry, color, rng):
    mask = Image.new("L", img.size, 0)
    md = ImageDraw.Draw(mask)
    md.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=255)
    perim = math.pi * (3 * (rx + ry) - math.sqrt((3 * rx + ry) * (rx + 3 * ry)))
    n = max(10, int(perim / (ry * 0.85)))
    for i in range(n):
        a = 2 * math.pi * i / n + rng.uniform(-0.05, 0.05)
        bx, by = cx + rx * 0.97 * math.cos(a), cy + ry * 0.92 * math.sin(a)
        r = rng.uniform(0.40, 0.50) * ry
        md.ellipse((bx - r, by - r, bx + r, by + r), fill=255)
    grown = mask.filter(ImageFilter.MaxFilter(9 * S - (9 * S + 1) % 2))
    edge = Image.eval(Image.composite(Image.new("L", img.size, 255), Image.new("L", img.size, 0),
                                      grown), lambda v: v)
    ring = Image.new("L", img.size, 0)
    ring.paste(edge, (0, 0))
    ring.paste(0, (0, 0), mask)
    ring = ring.filter(ImageFilter.GaussianBlur(0.6 * S))
    img.paste(Image.new("RGB", img.size, color), (0, 0), ring)


def render(spec, out_path, seed=None):
    rng = random.Random(seed if seed is not None else spec.get("title", ""))
    body_size = spec.get("body_size", 40)
    while True:
        img, overflow = _render(spec, rng, body_size)
        if not overflow or body_size <= 26:
            break
        body_size -= 2
        rng = random.Random(seed if seed is not None else spec.get("title", ""))
    print(f"body_size={body_size}", file=sys.stderr)
    img = img.resize((W // S, H // S), Image.LANCZOS)
    img.save(out_path)
    return out_path


def _render(spec, rng, body_size):
    img = Image.new("RGB", (W, H), (255, 255, 253))
    d = ImageDraw.Draw(img)

    # ---------- header: cloud title ----------
    compact = spec.get("compact", False)
    title = spec["title"]
    tsize = (50 if compact else 64) * S
    tfc = chain("Kalam-Regular.ttf", tsize)
    while tfc.width(title) > W * 0.62 and tsize > 36 * S:
        tsize -= 4 * S
        tfc = chain("Kalam-Regular.ttf", tsize)
    tw = tfc.width(title)
    cx, cy = W * 0.46, (95 if compact else 150) * S
    cloud(img, cx, cy, tw / 2 + 40 * S, (52 if compact else 70) * S, PURPLE, rng)
    d = ImageDraw.Draw(img)
    draw_line_text(d, cx - tw / 2, cy - tsize * 0.62, title, tfc, PURPLE, rng)

    # tag oval
    if spec.get("tag"):
        gfc = chain("Kalam-Regular.ttf", (38 if compact else 46) * S)
        gw = gfc.width(spec["tag"])
        ox, oy = W - MARGIN - gw / 2 - 20 * S, (190 if compact else 255) * S
        for k in range(2):
            j = rng.uniform(-3, 3) * S
            d.ellipse((ox - gw / 2 - 45 * S + j, oy - 42 * S, ox + gw / 2 + 45 * S, oy + 40 * S + j),
                      outline=PINK, width=4 * S)
        draw_line_text(d, ox - gw / 2, oy - 34 * S, spec["tag"], gfc, PINK, rng)

    # author
    y = (180 if compact else 330) * S
    afc = chain("Kalam-Regular.ttf", (36 if compact else 44) * S)
    author = "- " + spec.get("author", "By Devansh Arora")
    ax = MARGIN
    end = draw_line_text(d, ax, y, author, afc, PINK, rng)
    uy = (52 if compact else 62) * S
    wobbly_line(d, ax + afc.width("- "), y + uy, end - 10 * S, y + uy, PINK, 3 * S, rng)
    y += (85 if compact else 120) * S

    # banner (highlighted, boxed)
    if spec.get("banner"):
        bfc = chain("Kalam-Regular.ttf", 50 * S)
        bw = bfc.width(spec["banner"])
        bx = (W - bw) / 2
        hl = Image.new("RGBA", img.size, (0, 0, 0, 0))
        hd = ImageDraw.Draw(hl)
        hd.rounded_rectangle((bx - 22 * S, y + 6 * S, bx + bw + 22 * S, y + 70 * S), 8 * S,
                             fill=HILITE + (120,))
        img.paste(hl, (0, 0), hl)
        d = ImageDraw.Draw(img)
        d.rectangle((bx - 34 * S, y - 4 * S, bx + bw + 34 * S, y + 80 * S), outline=PURPLE, width=4 * S)
        draw_line_text(d, bx, y + 2 * S, spec["banner"], bfc, PURPLE, rng)
        y += (115 if compact else 140) * S

    # ---------- body ----------
    bsz = body_size * S
    body = chain("Kalam-Regular.ttf", bsz)
    head = chain("Kalam-Bold.ttf", int(bsz * 1.08))
    lh = bsz * 1.55
    left, right = MARGIN, W - MARGIN
    indent = 50 * S

    for blk in spec["blocks"]:
        t = blk["type"]
        if t == "heading":
            end = draw_line_text(d, left, y, blk["text"], head, GREEN, rng)
            wobbly_line(d, left, y + bsz * 1.32, end - 8 * S, y + bsz * 1.32, GREEN, 3 * S, rng)
            y += lh * 1.15
        elif t == "def":
            label = blk.get("label", "DEFINITION")
            lab = chain("Kalam-Regular.ttf", int(bsz * 1.05))
            d.text((left - 8 * S, y - 14 * S), "→", font=ImageFont.truetype(
                os.path.join(FONTS, "Shantell.ttf"), int(bsz * 1.3)), fill=AMBER)
            lx = left + 55 * S
            end = draw_line_text(d, lx, y, label + " :-", lab, AMBER, rng)
            wobbly_line(d, lx, y + bsz * 1.32, end - lab.width(" :-"), y + bsz * 1.32, AMBER, 3 * S, rng)
            first_w = right - end
            words = blk["text"].split()
            first = ""
            while words and body.width((first + " " + words[0]).strip()) <= first_w:
                first = (first + " " + words.pop(0)).strip()
            if first:
                draw_line_text(d, end + 10 * S, y, first, body, INK, rng)
            y += lh
            for line in wrap(" ".join(words), body, right - left - indent * 0.4):
                draw_line_text(d, left + indent * 0.4, y, line, body, INK, rng)
                y += lh
            y += lh * 0.35
        elif t == "arrow":
            d.text((left - 8 * S, y - 14 * S), "→", font=ImageFont.truetype(
                os.path.join(FONTS, "Shantell.ttf"), int(bsz * 1.3)), fill=INK)
            for i, line in enumerate(wrap(blk["text"], body, right - left - indent - 10 * S)):
                draw_line_text(d, left + indent + 10 * S, y, line, body, INK, rng)
                y += lh
            y += lh * 0.25
        elif t == "formula":
            ffc = chain("Kalam-Regular.ttf", int(bsz * 1.05))
            for line in wrap(blk["text"], ffc, right - left - 80 * S):
                fw = ffc.width(line)
                draw_line_text(d, (W - fw) / 2, y, line, ffc, BLUE, rng)
                y += lh * 1.05
            y += lh * 0.3
        elif t == "box":
            lines = wrap(blk["text"], body, right - left - 80 * S)
            top = y
            y += 18 * S
            for line in lines:
                draw_line_text(d, left + 40 * S, y, line, body, INK, rng)
                y += lh
            wobbly_rect(d, (left + 10 * S, top, right - 10 * S, y + 10 * S), PINK, 4 * S, rng)
            y += lh * 0.7
        elif t == "refs":
            rh = chain("Kalam-Bold.ttf", int(bsz * 0.9))
            draw_line_text(d, left, y, "References", rh, PURPLE, rng)
            y += lh * 0.9
            rfc = chain("Kalam-Regular.ttf", int(bsz * 0.72))
            rlh = bsz * 0.72 * 1.45
            for i, ref in enumerate(blk["items"], 1):
                for j, line in enumerate(wrap(f"[{i}] {ref}", rfc, right - left - 30 * S)):
                    draw_line_text(d, left + (0 if j == 0 else 40 * S), y, line, rfc, (90, 90, 100), rng)
                    y += rlh
            y += lh * 0.2
        else:  # text
            for line in wrap(blk["text"], body, right - left - indent * 0.4):
                draw_line_text(d, left + indent * 0.4, y, line, body, INK, rng)
                y += lh
            y += lh * 0.35

    # footer rule + signature
    fy = H - 70 * S
    overflow = y > fy - 20 * S
    wobbly_line(d, 40 * S, fy, W - 40 * S, fy, INK, 3 * S, rng, amp=1)
    sfc = chain("Kalam-Regular.ttf", 30 * S)
    sig = spec.get("footer", "#QuantNotes")
    draw_line_text(d, W - MARGIN - sfc.width(sig), fy + 10 * S, sig, sfc, PURPLE, rng)
    return img, overflow


if __name__ == "__main__":
    with open(sys.argv[1]) as f:
        spec = json.load(f)
    out = sys.argv[2]
    if "pages" in spec:
        stem, ext = os.path.splitext(out)
        for i, page in enumerate(spec["pages"], 1):
            print(render(page, f"{stem}-{i}{ext}"))
    else:
        print(render(spec, out))
