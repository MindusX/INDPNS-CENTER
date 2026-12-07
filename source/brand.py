#!/usr/bin/env python3
"""Generates the INDPNS logo set (SVG + PNG), favicon and social image into static/assets. Run once: python3 brand.py"""
import pathlib, io
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from art import *

ROOT = pathlib.Path(__file__).parent / "static" / "assets"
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
    mark = 54; gap = 14
    ty = 6 + (52 + cap) / 2          # baseline so the wordmark is centred on the mark
    W = mark + gap + w + pad * 2
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} 64" width="{W*0.9:.0f}" height="58" role="img" aria-label="INDPNS">'
            f'<g transform="translate({pad},0)">{mark_bars(bars)}</g>'
            f'<g transform="translate({pad+mark+gap+2},{ty:.1f})" fill="{text_color}">{wm}</g></svg>')

def mark_svg(bars=None):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64" role="img" aria-label="INDPNS">{mark_bars(bars)}</svg>'

def app_icon_svg():
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64"><rect width="64" height="64" rx="15" fill="#171447"/>'
            f'<g transform="translate(32 32) scale(.8) translate(-32 -32)">{mark_bars()}</g></svg>')

def png(svg, path, w, h=None, bg=None, scale=2):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": w, "height": h or w}, device_scale_factor=scale)
        pg.set_content(f'<body style="margin:0;background:{bg or "transparent"}"><div style="width:{w}px;height:{h or w}px;display:flex;align-items:center;justify-content:center">'
                       + svg.replace("<svg ", f'<svg style="width:100%;height:100%" ', 1).replace('width="', 'data-w="', 1) + "</div></body>")
        pg.screenshot(path=str(path), omit_background=bg is None); b.close()

if __name__ == "__main__":
    for d in ("brand", "icons", "images"): (ROOT / d).mkdir(parents=True, exist_ok=True)
    logo = logo_svg(); white = logo_svg("#FFFFFF")
    (ROOT/"brand/indpns-logo.svg").write_text(logo); (ROOT/"brand/indpns-logo-white.svg").write_text(white)
    (ROOT/"brand/indpns-mark.svg").write_text(mark_svg()); (ROOT/"icons/logo-mark.svg").write_text(mark_svg())
    (ROOT/"icons/favicon.svg").write_text(app_icon_svg()); (ROOT/"brand/indpns-app-icon.svg").write_text(app_icon_svg())
    png(logo, ROOT/"brand/indpns-logo.png", 640, 200)
    png(white, ROOT/"brand/indpns-logo-white.png", 640, 200)
    png(mark_svg(), ROOT/"brand/indpns-mark-512.png", 256)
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
