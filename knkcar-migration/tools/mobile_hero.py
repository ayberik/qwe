"""Phone version (v3) of the owner's square 'SNOWSOCKS' design (sent 2026-11-30): socks left, chains right,
five points each, close-ups with contact surface and traction. The photo comes from the owner's design; the bag is
moved right so it sits fully inside the crop (the design's text panel covers everything left of x 253)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, os, sys
# Usage: python3 tools/mobile_hero.py [out.jpg] [original.png]
#   Without original.png it uses design/owner-square-design.jpeg, a phone screenshot of the design (v3, media 216).
#   With the owner's original square PNG (media 228, 1254px, 1.108x the screenshot) the photo is sharper (v4, media 230).
K = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'design') + '/'
F = K + 'fonts/barlow-condensed-latin-%s-italic.woff'
font = lambda w, s: ImageFont.truetype(F % w, s)
W = 1080
DEEP, RED, DRED, GREEN, WHITE, INK = (9, 14, 56), (215, 38, 46), (160, 18, 28), (32, 168, 74), (255, 255, 255), (16, 24, 78)
if len(sys.argv) > 2:
    sq = Image.open(sys.argv[2]).convert('RGB')
else:
    sq = Image.open(K + 'owner-square-design.jpeg').convert('RGB').crop((23, 12, 1155, 1137))  # drop the screenshot's grey border
k = sq.width / 1132  # the coordinates below were measured on the 1132px screenshot
c = lambda v: int(round(v * k))
probe = ImageDraw.Draw(Image.new('RGB', (10, 10)))

def vgrad(w, h, top, bottom):
    g = Image.new('RGB', (w, h), top); d = ImageDraw.Draw(g)
    for y in range(h):
        t = y / max(1, h - 1); d.line([(0, y), (w, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip(top, bottom)))
    return g

def wrap(text, f, maxw):
    lines, cur = [], ''
    for w_ in text.split():
        t = (cur + ' ' + w_).strip()
        if probe.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w_
    return lines + [cur]

def fit(text, weight, size, maxw):
    while size > 20 and probe.textlength(text, font=font(weight, size)) > maxw: size -= 1
    return font(weight, size)

# ---------- 1. header
HH = 206
head = vgrad(W, HH, (8, 12, 48), (24, 32, 104)); d = ImageDraw.Draw(head)
logo = Image.open(K + 'site-logo.png').convert('RGBA'); lh = 162
logo = logo.resize((int(logo.width * lh / logo.height), lh), Image.LANCZOS); head.paste(logo, (26, 22), logo)
x0 = 26 + logo.width + 24
f_title = fit('SNOWSOCKS', '800', 132, W - 36 - x0)
d.text((x0, 0), 'SNOWSOCKS', font=f_title, fill=WHITE)
ry0, ry1, sk, rib_end = 140, 194, 16, W - 118
d.polygon([(x0 - 6 + sk, ry0), (rib_end, ry0), (rib_end - sk, ry1), (x0 - 6, ry1)], fill=RED)
f_rib = fit('PRO SERIES FOR MAXIMUM GRIP', '700', 40, rib_end - x0 - 30)
t = 'PRO SERIES FOR MAXIMUM GRIP'; tw = d.textlength(t, font=f_rib)
d.text((x0 - 6 + (rib_end - (x0 - 6) - tw) / 2 + 3, ry0 + 5), t, font=f_rib, fill=WHITE)
for i in range(3):  # the design's "///"
    bx = rib_end + 14 + i * 28; d.polygon([(bx + sk, ry0), (bx + sk + 14, ry0), (bx + 14, ry1), (bx, ry1)], fill=WHITE)

# ---------- 2. photo
work = sq.copy()
# a) erase the bag's old handle with the dark trousers just above it
box, dy = tuple(c(v) for v in (232, 622, 364, 671)), c(46)
patch = sq.crop((box[0], box[1] - dy, box[2], box[3] - dy))
m = Image.new('L', patch.size, 0); ImageDraw.Draw(m).rectangle([3, 3, patch.width - 4, patch.height - 4], fill=255)
work.paste(patch, box[:2], m.filter(ImageFilter.GaussianBlur(2 * k)))
# b) cut the bag out (body = rounded box, handle = its red pixels) and put it back 79 px to the right
bb, DX = tuple(c(v) for v in (170, 624, 432, 848)), c(79)
bag = sq.crop(bb); a = np.asarray(bag).astype(int)
body = Image.new('L', bag.size, 0)
ImageDraw.Draw(body).rounded_rectangle([c(174) - bb[0], c(667) - bb[1], c(427) - bb[0], c(842) - bb[1]], radius=c(18), fill=255)
red = (a[..., 0] > 135) & (a[..., 0] - a[..., 1] > 55) & (a[..., 0] - a[..., 2] > 35)
hm = np.zeros(red.shape, bool); hy0, hy1, hx0, hx1 = c(628) - bb[1], c(672) - bb[1], c(233) - bb[0], c(360) - bb[0]
hm[hy0:hy1, hx0:hx1] = red[hy0:hy1, hx0:hx1]
handle = Image.fromarray((hm * 255).astype('uint8')).filter(ImageFilter.MaxFilter(3))
mask = Image.fromarray(np.maximum(np.asarray(body), np.asarray(handle))).filter(ImageFilter.GaussianBlur(0.7))
sh = Image.new('L', work.size, 0); ImageDraw.Draw(sh).ellipse([c(174) + DX + c(8), c(830), c(427) + DX - c(4), c(853)], fill=120)
work.paste(Image.new('RGB', work.size, (24, 34, 64)), (0, 0), sh.filter(ImageFilter.GaussianBlur(6 * k)))
work.paste(bag, (bb[0] + DX, bb[1]), mask)
X0, X1, Y0, Y1 = c(253), c(880), c(204), c(856)
crop = work.crop((X0, Y0, X1, Y1)); s = W / crop.width; ph = round(crop.height * s)
photo = crop.resize((W, ph), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.6, percent=55, threshold=2))
pd = ImageDraw.Draw(photo, 'RGBA'); fade = 34
for i in range(fade):
    pd.line([(0, ph - fade + i), (W, ph - fade + i)], fill=DEEP + (int(255 * ((i + 1) / fade) ** 1.6),))

# ---------- 3. comparison panel + close-ups
cols = [("K&K", "SNOW SOCKS", ["Installs in About 5 Minutes", "Lightweight & Easy to Store", "Quiet & Smooth Ride",
                                "Safe for Tires and Rims", "ABS & ESC Compatible"], GREEN,
         ((c(139), c(966)), c(95), RED), "100% Contact Surface", "Maximum Traction"),
        ("TRADITIONAL", "SNOW CHAINS", ["Complicated & Time-Consuming", "Heavy & Bulky", "Loud & Vibrating",
                                         "Can Damage Tires and Rims", "Interferes with Vehicle Electronics"], RED,
         ((c(675), c(966)), c(91), (40, 44, 56)), "30% Contact Surface", "Limited Traction")]
colw, padl, icon, gap = W // 2, 30, 46, 18
f_ct, f_it = font('800', 60), font('600', 40)
textw = colw - padl - icon - 16 - 26
def items_h(items): return sum(max(icon, len(wrap(it, f_it, textw)) * 44) for it in items) + gap * (len(items) - 1)
top_h = 40 + 2 * 60 + 30
list_h = max(items_h(c[2]) for c in cols)
CIRC, RING = 168, 8
row_h = CIRC + 2 * RING + 8
PH = top_h + list_h + 46 + row_h + 34
panel = vgrad(W, PH, DEEP, (20, 28, 98)); pd = ImageDraw.Draw(panel)
pd.line([(colw + 12, 24), (colw - 12, top_h + list_h + 14)], fill=RED, width=5)
for ci, (t1, t2, items, c, (cc, cr, ring), l1, l2) in enumerate(cols):
    x = ci * colw + padl + (10 if ci else 0); y = 40
    pd.text((x, y - 4), t1, font=f_ct, fill=WHITE); pd.text((x, y + 56), t2, font=f_ct, fill=WHITE)
    pd.rectangle([x + 2, y + 128, x + 160, y + 134], fill=RED)
    y = top_h
    for it in items:
        lines = wrap(it, f_it, textw); bh = max(icon, len(lines) * 44); cy = y + bh // 2; cx = x + icon // 2
        pd.ellipse([cx - icon // 2 - 3, cy - icon // 2 - 3, cx + icon // 2 + 3, cy + icon // 2 + 3], fill=WHITE)
        pd.ellipse([cx - icon // 2, cy - icon // 2, cx + icon // 2, cy + icon // 2], fill=c)
        if c == RED:
            r = 10; pd.line([(cx - r, cy - r), (cx + r, cy + r)], fill=WHITE, width=7); pd.line([(cx - r, cy + r), (cx + r, cy - r)], fill=WHITE, width=7)
        else:
            pd.line([(cx - 12, cy + 1), (cx - 4, cy + 9), (cx + 12, cy - 8)], fill=WHITE, width=7, joint='curve')
        ty = y + (bh - len(lines) * 44) // 2 - 5
        for ln in lines: pd.text((x + icon + 16, ty), ln, font=f_it, fill=WHITE); ty += 44
        y += bh + gap
    # close-up circle overlapping a white rounded box with the two labels (as in the design)
    ry = PH - 34 - row_h; left = ci * colw + 18; right = (ci + 1) * colw - 18
    D_ = CIRC + 2 * RING; ccx, ccy = left + D_ // 2, ry + D_ // 2
    bh_ = 148; by0 = ccy - bh_ // 2
    pd.rounded_rectangle([ccx, by0, right, by0 + bh_], radius=bh_ // 2, fill=WHITE)
    pd.ellipse([ccx - D_ // 2 - 2, ccy - D_ // 2 - 2, ccx + D_ // 2 + 2, ccy + D_ // 2 + 2], fill=(210, 216, 230))
    pd.ellipse([ccx - D_ // 2, ccy - D_ // 2, ccx + D_ // 2, ccy + D_ // 2], fill=WHITE)
    pd.ellipse([ccx - CIRC // 2 - 5, ccy - CIRC // 2 - 5, ccx + CIRC // 2 + 5, ccy + CIRC // 2 + 5], fill=ring)
    (sx, sy) = cc
    disc = sq.crop((sx - cr, sy - cr, sx + cr, sy + cr)).resize((CIRC, CIRC), Image.LANCZOS)
    mk = Image.new('L', (CIRC * 4, CIRC * 4), 0); ImageDraw.Draw(mk).ellipse([0, 0, CIRC * 4 - 1, CIRC * 4 - 1], fill=255)
    panel.paste(disc, (ccx - CIRC // 2, ccy - CIRC // 2), mk.resize((CIRC, CIRC), Image.LANCZOS))
    tx0, tx1 = ccx + D_ // 2 + 12, right - 22
    f1 = fit(l1, '700', 40, tx1 - tx0); w1 = pd.textlength(l1, font=f1)
    pd.text((tx0 + (tx1 - tx0 - w1) / 2, by0 + 14), l1, font=f1, fill=INK)
    py0, py1 = by0 + 70, by0 + bh_ - 18
    pd.rounded_rectangle([tx0 - 4, py0, tx1 + 4, py1], radius=(py1 - py0) // 2, fill=DRED)
    pd.rounded_rectangle([tx0 - 2, py0 + 1, tx1 + 2, py1 - 3], radius=(py1 - py0) // 2, fill=RED)
    f2 = fit(l2, '700', 38, tx1 - tx0 - 24); w2 = pd.textlength(l2, font=f2)
    pd.text((tx0 + (tx1 - tx0 - w2) / 2, py0 + 4), l2, font=f2, fill=WHITE)

out = Image.new('RGB', (W, HH + ph + PH), DEEP)
out.paste(head, (0, 0)); out.paste(photo, (0, HH)); out.paste(panel, (0, HH + ph))
fn = sys.argv[1] if len(sys.argv) > 1 else 'snow-socks-vs-traditional-chains-mobile-v3.jpg'
out.save(fn, 'JPEG', quality=81, optimize=True, progressive=True)
print(out.size, os.path.getsize(fn) // 1024, 'KB', 'fonts', f_title.size, f_rib.size)
