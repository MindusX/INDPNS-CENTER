"""Brand colours, icons and isometric illustrations shared by build.py and brand.py."""
INDIGO, ORANGE, GREEN, SKY, PINK = "#4B3FE4", "#F4561B", "#14A869", "#1B9CF2", "#E8409A"
INK, DEEP = "#16131F", "#1E1A5A"

ICONS = {
 "window":'<rect x="3" y="4" width="22" height="20" rx="3"/><path d="M3 10h22M7 7h.1M10 7h.1M8 15h8M8 19h12"/>',
 "bag":'<path d="M6 9h16l1.500 16h-19zM10 11V7a4 4 0 0 1 8 0v4"/>',
 "cloud":'<path d="M8 22a5 5 0 0 1-.500-10 7 7 0 0 1 13.500 1.500A4.300 4.300 0 0 1 20.500 22z"/>',
 "card":'<rect x="3" y="6" width="22" height="16" rx="3"/><path d="M3 11h22M7 18h5"/>',
 "forge":'<path d="M12 4c1 6 3 8 9 9-6 1-8 3-9 9-1-6-3-8-9-9 6-1 8-3 9-9zM22 3v6M19 6h6"/>',
 "code":'<path d="m10 8-6 6 6 6M18 8l6 6-6 6"/>',
}
def icon(n, cls="ico"):
    return f'<svg class="{cls}" viewBox="0 0 28 28" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICONS[n]}</svg>'

def mark_bars(colors=None):
    c = colors or [ORANGE, GREEN, INDIGO, SKY, PINK]
    spec = [(9,6,46),(19,17,26),(19,28,26),(19,39,26),(9,50,46)]
    return "".join(f'<rect x="{x}" y="{y}" width="{w}" height="8" rx="4" fill="{c[i]}"/>' for i,(x,y,w) in enumerate(spec))

# ---------- isometric illustration ----------
def _card(x, y, w, h, fill, dark, z, body="", r=6):
    m = "matrix(.866 .5 -.866 .5 0 0)"
    sh = f'<g transform="translate(180,70)"><g transform="{m}"><rect x="{x+7}" y="{y+7}" width="{w}" height="{h}" rx="{r}" fill="#1E1A5A" opacity=".13"/></g></g>'
    side = f'<g transform="translate(180,{70-z+7})"><g transform="{m}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{dark}"/></g></g>'
    top = f'<g transform="translate(180,{70-z})"><g transform="{m}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"/><g transform="translate({x},{y})">{body}</g></g></g>'
    return sh + side + top

def _bubble(cx, cy, ic, accent=INDIGO):
    return (f'<g transform="translate({cx-22},{cy-22})"><rect width="44" height="44" rx="14" fill="#DEDAFA" opacity=".95"/>'
            f'<g transform="translate(8,8) scale(.99)" color="{accent}">{ICONS[ic].join(["<g fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\">","</g>"])}</g></g>')

def lines(x, y, n, w, col, gap=9, h=4):
    return "".join(f'<rect x="{x}" y="{y+i*gap}" width="{w*(1 if i%2==0 else .62)}" height="{h}" rx="2" fill="{col}"/>' for i in range(n))

def slab(kind, accent, uid=""):
    S, t = 150, 22
    top = f'M180 70L310 145L180 220L50 145Z'
    left = f'M50 145L180 220L180 {220+t}L50 {145+t}Z'
    right = f'M310 145L180 220L180 {220+t}L310 {145+t}Z'
    plate = (f'<defs><linearGradient id="g{kind}{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#E7E4FB"/></linearGradient></defs>'
             f'<ellipse cx="180" cy="{228+t}" rx="150" ry="26" fill="#1E1A5A" opacity=".08"/>'
             f'<path d="{left}" fill="#CFCBF0" stroke="#CFCBF0" stroke-width="12" stroke-linejoin="round"/>'
             f'<path d="{right}" fill="#B9B4E6" stroke="#B9B4E6" stroke-width="12" stroke-linejoin="round"/>'
             f'<path d="{top}" fill="url(#g{kind}{uid})" stroke="url(#g{kind}{uid})" stroke-width="12" stroke-linejoin="round"/>')
    ad = {INDIGO:"#352BB0", ORANGE:"#C23D0C", GREEN:"#0E7F4E", SKY:"#1478BF", PINK:"#B82B76"}.get(accent, "#222")
    if kind == "forge":
        body = (_card(18,30,74,56,DEEP,"#100E38",16, lines(10,12,4,52,"#8F86FF",11,5)+f'<rect x="10" y="48" width="22" height="5" rx="2.500" fill="{accent}"/>')
              + _card(66,82,62,44,accent,ad,26, lines(10,12,3,38,"#FFFFFF",11,5)))
        fl = _bubble(70,76,"forge",accent) + _bubble(300,70,"code")
    elif kind == "market":
        cells = ""
        for i,(x,y,f,d) in enumerate([(20,24,accent,ad),(84,24,"#FFFFFF","#C9C5EC"),(20,84,"#FFFFFF","#C9C5EC"),(84,84,DEEP,"#100E38")]):
            cells += _card(x,y,52,52,f,d,14+i%2*10, f'<rect x="10" y="38" width="30" height="5" rx="2.500" fill="{accent if f!=accent else "#fff"}" opacity=".85"/>',8)
        body = cells; fl = _bubble(70,76,"bag",accent) + _bubble(300,70,"card")
    elif kind == "studio":
        win = (f'<rect width="100" height="14" rx="6" fill="{accent}"/><circle cx="9" cy="7" r="2.500" fill="#fff"/><circle cx="17" cy="7" r="2.500" fill="#fff" opacity=".6"/>'
               + f'<rect x="10" y="26" width="38" height="46" rx="5" fill="#E7E4FB"/>' + lines(56,26,4,34,"#CFCBF0",11,6)
               + f'<rect x="56" y="62" width="32" height="12" rx="6" fill="{accent}"/>')
        body = _card(14,22,100,84,"#FFFFFF","#C9C5EC",18,win) + _card(76,90,58,40,DEEP,"#100E38",30, lines(10,10,3,36,"#8F86FF",10,5))
        fl = _bubble(70,76,"window",accent) + _bubble(300,70,"forge")
    elif kind == "cloud":
        body = (_card(18,92,100,40,DEEP,"#100E38",10, lines(10,12,2,50,"#8F86FF",12,5)+f'<circle cx="86" cy="20" r="5" fill="{accent}"/>',8)
              + _card(22,56,100,40,"#FFFFFF","#C9C5EC",24, lines(10,12,2,50,"#CFCBF0",12,5)+f'<circle cx="86" cy="20" r="5" fill="{GREEN}"/>',8)
              + _card(26,20,100,40,accent,ad,38, lines(10,12,2,50,"#FFFFFF",12,5)+'<circle cx="86" cy="20" r="5" fill="#fff"/>',8))
        fl = _bubble(70,76,"cloud",accent) + _bubble(300,70,"code")
    else:  # pay
        body = (_card(14,28,92,58,accent,ad,16,'<rect x="10" y="10" width="20" height="14" rx="3" fill="#FFE9A8"/>'+lines(10,36,2,58,"#fff",10,5),8)
              + _card(70,76,64,54,"#FFFFFF","#C9C5EC",30,f'<circle cx="32" cy="20" r="11" fill="{GREEN}"/><path d="m27 20 4 4 7-8" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'+lines(10,38,2,44,"#CFCBF0",9,5),8))
        fl = _bubble(70,76,"card",accent) + _bubble(300,70,"forge")
    return f'<svg class="iso" viewBox="0 0 360 290" aria-hidden="true" focusable="false">{plate}{body}{fl}</svg>'
