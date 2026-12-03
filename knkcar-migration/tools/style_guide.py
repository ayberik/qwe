#!/usr/bin/env python3
"""Build knkcar-migration/design/style-guide.html, the visual style guide for knkcar.com.

The source is design/style-guide.src.html. This script embeds the site's Google Fonts (latin
subset) and a few images from the live site as data URIs, so the finished page opens anywhere
without network access (a chat side panel, offline, an email attachment).

Run from the repository root:
    python3 -I knkcar-migration/tools/style_guide.py
Needs Pillow and network access to fonts.googleapis.com, fonts.gstatic.com and knkcar.com.
The rules the page shows live in DESIGN.md (repository root); change both together.
"""
import base64
import io
import os
import re
import ssl
import urllib.request
from pathlib import Path

from PIL import Image

KIT = Path(__file__).resolve().parents[1]
SRC = KIT / "design" / "style-guide.src.html"
OUT = KIT / "design" / "style-guide.html"
LOGO = KIT / "design" / "site-logo.png"
FONTS_CSS = ("https://fonts.googleapis.com/css2?family=DM+Sans:wght@500;600;700"
             "&family=Jost:ital,wght@0,400;0,500;0,700;1,400;1,700&family=Krona+One&display=swap")
UPLOADS = "https://knkcar.com/wp-content/uploads/2026/11/"
IMAGES = {  # placeholder: (live media URL, width in px)
    "@IMG_SOCKS@": (UPLOADS + "knk-ekran-gapra1-4nta1-4sa1-4-2024-11-13-163512-768x768.png", 480),
    "@IMG_MATS@": (UPLOADS + "knk-91nx5uovuxs._ac_sl1500_-768x841.jpg", 420),
    "@IMG_VIDEO@": (UPLOADS + "yt-aUuV6Yljcx4-768x432.jpg", 640),
}
# Google Fonts serves woff2 only to browsers it recognises. Use this only for the fonts CSS:
# the Hostinger CDN in front of knkcar.com answers 429 to a browser name that is not a browser.
BROWSER_UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
PLAIN_UA = "knkcar-style-guide/1.0"


def ssl_context():
    for cafile in (os.environ.get("SSL_CERT_FILE"), "/root/.ccr/ca-bundle.crt"):
        if cafile and os.path.exists(cafile):
            return ssl.create_default_context(cafile=cafile)
    return ssl.create_default_context()


CTX = ssl_context()


def fetch(url, ua=PLAIN_UA):
    req = urllib.request.Request(url, headers={"User-Agent": ua})
    with urllib.request.urlopen(req, context=CTX, timeout=60) as resp:
        return resp.read()


def data_uri(mime, raw):
    return f"data:{mime};base64,{base64.b64encode(raw).decode('ascii')}"


def font_css():
    """Latin @font-face rules with the woff2 files inlined; one rule per file (variable fonts)."""
    css = fetch(FONTS_CSS, BROWSER_UA).decode("utf-8")
    groups = {}
    for subset, body in re.findall(r"/\*\s*([\w-]+)\s*\*/\s*@font-face\s*{([^}]*)}", css):
        if subset != "latin":
            continue
        prop = dict((k.strip(), v.strip()) for k, v in re.findall(r"([\w-]+)\s*:\s*([^;]+);", body))
        url = re.search(r"url\(([^)]+)\)", prop["src"]).group(1)
        key = (prop["font-family"], prop["font-style"], url)
        groups.setdefault(key, {"weights": [], "range": prop.get("unicode-range", "")})
        groups[key]["weights"] += [int(w) for w in prop["font-weight"].split()]
    rules = []
    for (family, style, url), g in groups.items():
        lo, hi = min(g["weights"]), max(g["weights"])
        weight = str(lo) if lo == hi else f"{lo} {hi}"
        src = data_uri("font/woff2", fetch(url))
        rules.append(f"@font-face{{font-family:{family};font-style:{style};font-weight:{weight};"
                     f"font-display:swap;src:url({src}) format('woff2');unicode-range:{g['range']}}}")
    families = {k[0] for k in groups}
    assert len(families) == 3, f"expected Krona One, Jost and DM Sans, got {families}"
    return "\n".join(rules)


def jpeg(raw, width):
    im = Image.open(io.BytesIO(raw))
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        flat = Image.new("RGB", im.size, (255, 255, 255))
        flat.paste(im, mask=im.split()[-1])
        im = flat
    im = im.convert("RGB")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=80, optimize=True, progressive=True)
    return data_uri("image/jpeg", buf.getvalue())


def logo_png(height=112):
    im = Image.open(LOGO).convert("RGBA")
    im = im.resize((round(im.width * height / im.height), height), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    return data_uri("image/png", buf.getvalue())


def main():
    html = SRC.read_text(encoding="utf-8")
    html = re.sub(r"<!-- Source template\..*?-->",
                  "<!-- Built from design/style-guide.src.html by tools/style_guide.py. "
                  "Edit the source and rebuild; the rules are in DESIGN.md. -->", html, flags=re.S)
    html = html.replace("/*@FONTS@*/", font_css())
    html = html.replace("@LOGO@", logo_png())
    for marker, (url, width) in IMAGES.items():
        html = html.replace(marker, jpeg(fetch(url), width))
    left = re.findall(r"@(?:LOGO|IMG_\w+)@|/\*@FONTS@\*/", html)
    assert not left, f"placeholders left: {left}"
    OUT.write_text(html, encoding="utf-8")
    print(f"wrote {OUT} ({len(html.encode('utf-8')) // 1024} KB)")


if __name__ == "__main__":
    main()
