"""Read the tire sizes from a K&K size chart image: find the table grid, read each cell on its own, keep valid sizes.
Usage: OMP_THREAD_LIMIT=1 python3 -I tools/chart_ocr.py <chart.png> > <ocr_dir>/<size>.json   (needs tesseract; run one per chart)."""
import sys, re, subprocess, json, numpy as np
from PIL import Image, ImageOps
TIRE = re.compile(r'^(\d{3}/\d{2}R\d{2}(\.\d)?|\d{2}x\d{1,2}\.\d{2}R\d{2}(\.\d)?|\d{1,2}(\.\d{1,2})? ?R\d{2}(\.\d)?)$')
def grid(a, axis):
    # grid lines are blue: (b > 150, r < 120); count blue pixels along rows/cols
    blue = (a[..., 2] > 150) & (a[..., 0] < 120) & (a[..., 1] < 190)
    prof = blue.sum(axis=axis); thr = prof.max() * 0.5
    idx = np.where(prof > thr)[0]; lines = []
    for i in idx:
        if not lines or i - lines[-1][-1] > 3: lines.append([i])
        else: lines[-1].append(i)
    return [(l[0], l[-1]) for l in lines]
def ocr(img):
    big = ImageOps.expand(img.resize((img.width * 3, img.height * 3), Image.LANCZOS), border=20, fill='white')
    r = subprocess.run(['tesseract', '-', '-', '--psm', '7', '-c', 'tessedit_char_whitelist=0123456789/xRX. "'], input=_png(big), capture_output=True)
    return r.stdout.decode().strip()
def _png(im):
    import io; b = io.BytesIO(); im.save(b, 'PNG'); return b.getvalue()
src = Image.open(sys.argv[1]).convert('RGB'); a = np.asarray(src).astype(int)
rows, cols = grid(a, 1), grid(a, 0)
out, bad = [], []
for ci in range(len(cols) - 1):
    x0, x1 = cols[ci][1] + 2, cols[ci + 1][0] - 1
    if x1 - x0 < 40: continue
    for ri in range(len(rows) - 1):
        y0, y1 = rows[ri][1] + 2, rows[ri + 1][0] - 1
        if y1 - y0 < 12: continue
        cell = src.crop((x0, y0, x1, y1)); g = np.asarray(cell.convert('L'))
        if (g < 110).sum() < 25: continue          # empty cell
        t = ocr(ImageOps.grayscale(cell)).replace(' ', '').replace('X', 'x')
        if re.fullmatch(r'\d{2}"?', t.replace('"', '')) and ri == 0: continue  # rim header
        (out if TIRE.match(t) else bad).append((ci, ri, t))
print(json.dumps({'cols': len(cols), 'rows': len(rows), 'sizes': [t for _, _, t in out], 'unread': bad}))
