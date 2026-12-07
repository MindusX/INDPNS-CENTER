#!/usr/bin/env python3
"""Generates the INDPNS logo set (SVG + PNG), favicon and social image into static/assets. Run once: python3 brand.py"""
import pathlib, io
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from art import *

from PIL import Image
ROOT = pathlib.Path(__file__).parent / "static" / "assets"
import base64, io
SRC = pathlib.Path(__file__).parent / "brand-src" / "indpns-logo-source.webp"

def build_mark():
    """Official INDPNS symbol: crops the supplied transparent image to its content and centres it on a square canvas."""
    im = Image.open(SRC).convert("RGBA")  # the supplied file is already transparent
    im = im.crop(im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox())
    side = max(im.size); pad = int(side * 0.02); side += pad * 2
    sq = Image.new("RGBA", (side, side), (0, 0, 0, 0)); sq.paste(im, ((side - im.width) // 2, (side - im.height) // 2))
    return sq.resize((1024, 1024), Image.LANCZOS)

_MARK = build_mark()
def mark_uri(px=256):
    b = io.BytesIO(); _MARK.resize((px, px), Image.LANCZOS).save(b, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()

FONT = "/usr/share/fonts/truetype/google-fonts/ofl/gelasio/Gelasio[wght].ttf"

def wordmark(text="INDPNS", size=46, track=3):
    f = instancer.instantiateVariableFont(TTFont(FONT), {"wght": 700})
    gs, cmap, hm, upm = f.getGlyphSet(), f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm
    k = size / upm; x = 0; out = []
    for ch in text:
        g = cmap[ord(ch)]; pen = SVGPathPen(gs); gs[g].draw(pen)
        out.append(f'<path transform="translate({x:.1f},0) scale({k:.5f},{-k:.5f})" d="{pen.getCommands()}"/>')
        x += hm[g][0] * k + track
    cap = f["OS/2"].sCapHeight * k
    return "".join(out), x - track, cap

def logo_svg(text_color="#2A1FA8", bars=None, pad=4):
    wm, w, cap = wordmark()
    mark = 60; gap = 12
    ty = 2 + (60 + cap) / 2          # baseline so the wordmark is centred on the mark
    W = mark + gap + w + pad * 2
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} 64" width="{W*0.9:.0f}" height="58" role="img" aria-label="INDPNS">'
            f'<image href="{mark_uri(256)}" x="{pad}" y="2" width="60" height="60"/>'
            f'<g transform="translate({pad+mark+gap+2},{ty:.1f})" fill="{text_color}">{wm}</g></svg>')

def mark_svg(bars=None):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64" role="img" aria-label="INDPNS"><image href="{mark_uri(512)}" width="64" height="64"/></svg>'

def app_icon_svg():
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64"><rect width="64" height="64" rx="15" fill="#FFFFFF"/>'
            f'<image href="{mark_uri(512)}" x="7" y="7" width="50" height="50"/></svg>')

def png(svg, path, w, h=None, bg=None, scale=2):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": w, "height": h or w}, device_scale_factor=scale)
        pg.set_content(f'<body style="margin:0;background:{bg or "transparent"}"><div style="width:{w}px;height:{h or w}px;display:flex;align-items:center;justify-content:center">'
                       + svg.replace("<svg ", f'<svg style="width:100%;height:100%" ', 1).replace('width="', 'data-w="', 1) + "</div></body>")
        pg.screenshot(path=str(path), omit_background=bg is None); b.close()

if __name__ == "__main__":
    for d in ("brand", "icons", "images"): (ROOT / d).mkdir(parents=True, exist_ok=True)
    logo = logo_svg()
    (ROOT/"brand/indpns-logo.svg").write_text(logo)
    _MARK.save(ROOT/"brand/indpns-mark.png"); _MARK.save(ROOT/"brand/indpns-mark.webp", quality=95)
    (ROOT/"brand/indpns-mark.svg").write_text(mark_svg()); (ROOT/"icons/logo-mark.svg").write_text(mark_svg())
    (ROOT/"icons/favicon.svg").write_text(app_icon_svg()); (ROOT/"brand/indpns-app-icon.svg").write_text(app_icon_svg())
    png(logo, ROOT/"brand/indpns-logo.png", 640, 200)
    _MARK.resize((512,512), Image.LANCZOS).save(ROOT/"brand/indpns-mark-512.png")
    png(app_icon_svg(), ROOT/"brand/indpns-app-icon-512.png", 256)
    png(app_icon_svg(), ROOT/"icons/apple-touch-icon.png", 90, 90, scale=2)
    from PIL import Image
    Image.open(ROOT/"brand/indpns-app-icon-512.png").save(ROOT/"icons/favicon.ico", sizes=[(16,16),(32,32),(48,48)])
    print("brand ok")

def og_image():
    """1200x630 social sharing image (needs Playwright)."""
    from playwright.sync_api import sync_playwright
    import base64
    font = "data:font/woff;base64," + base64.b64encode((ROOT / "fonts/dmsans.woff").read_bytes()).decode()
    svg = slab("studio", INDIGO, "og").replace('class="iso"', 'width="560" height="451"')
    html = f'''<style>@font-face{{font-family:D;src:url({font});font-weight:100 1000}}
body{{margin:0;width:1200px;height:630px;background:#FBFBFE;font-family:D;position:relative;overflow:hidden}}
.glow{{position:absolute;inset:0;background:radial-gradient(40% 60% at 85% 20%,rgba(232,64,154,.14),transparent 70%),radial-gradient(45% 60% at 10% 0%,rgba(75,63,228,.14),transparent 70%)}}
svg.l{{position:absolute;left:72px;top:64px;height:64px}}
h1{{position:absolute;left:72px;top:210px;width:600px;margin:0;font-size:84px;line-height:1;letter-spacing:-3.5px;color:#16131F;font-weight:720}}
p{{position:absolute;left:72px;bottom:64px;margin:0;font-size:28px;color:#6C6B7D;width:560px;line-height:1.35}}
.art{{position:absolute;right:-30px;top:110px}}</style>
<div class="glow"></div>{logo_svg().replace('width="', 'data-w="', 1).replace("<svg ", '<svg class="l" ', 1)}
<h1>Everything digital business runs on.</h1><p>Mindus Forge · Market · Studio · Cloud · Pay</p><div class="art">{svg}</div>'''
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
        pg.set_content(html); pg.wait_for_timeout(500)
        pg.screenshot(path=str(ROOT / "images/og.png")); b.close()

if __name__ == "__main__":
    og_image(); print("og ok")
