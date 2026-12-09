#!/usr/bin/env python3
"""Gimbalabs Community Member ID Card — CR80 portrait (54 x 85.6 mm), front + back.

Built from the hex-lattice business-card reference: light node lattice, a dark hex
centrepiece on the front and a hex tab dropping from the top edge on the back,
re-drawn in official Gimbalabs Season 7 tokens with Phosphor Icons and Geist.

Outputs (next to this script):
  front.svg, back.svg                       editable vector sources (text set in Geist)
  previews/front.png, previews/back.png     3x renders (1620 x 2568)
  previews/mockup.png                       both sides side by side for review
  gimbalabs-community-id-card-print.pdf     2-page print file at exact CR80 size

Edit MEMBER below and re-run:  python3 build_id_card.py
"""
import base64
import io
import math
import pathlib
import re
import subprocess

import segno
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
KIT = HERE.parent.parent
PREV = HERE / 'previews'
PREV.mkdir(exist_ok=True)
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

# ------------------------------------------------------------------ member data
MEMBER = {
    'first': 'Temi',
    'last': 'Adeyemi',
    'role': 'Open Spaces Contributor',
    'id': 'GL-S7-0142',
    'valid': 'Dec 2026',
    'guild': 'Open Spaces Guild',
    'since': 'Member since March 2024',
    'status': 'Verified contributor',
    'site': 'gimbalabs.com',
    'github': 'github.com/temi-adeyemi',
    'verify_url': 'https://gimbalabs.com',
    'photo': '/Users/mac/.gemini/antigravity/brain/b4d5f362-2621-47c3-ae64-c47df3e4b2a8/temi_lagos_paid_smile_1795521691462.jpg',
    'photo_crop': (455, 30, 955, 530),  # square face crop in the source photo
}

# ------------------------------------------------------------------ tokens
NAVY = '#070E2B'      # Abyss Navy
DARKBLUE = '#001E64'  # Founding Dark-Blue
TURQ_D = '#00C3B4'    # Turquoise D (light surfaces)
TURQ_L = '#00DCC8'    # Turquoise L (dark surfaces)
TEAL_AA = '#008578'   # WCAG AA teal on light
PAPER = '#F8F7F2'     # Editorial Paper
INK2 = '#3E4C63'
W, H = 540, 856       # 10 px per mm
RADIUS = 32           # CR80 3.18 mm corner


# ------------------------------------------------------------------ helpers
def hex_pts(cx, cy, r, pointy=True):
    off = -90 if pointy else 0
    return [(cx + r * math.cos(math.radians(off + 60 * i)),
             cy + r * math.sin(math.radians(off + 60 * i))) for i in range(6)]


def pts_str(pts):
    return ' '.join(f'{x:.2f},{y:.2f}' for x, y in pts)


def lattice(r, stroke, node, stroke_w=1.0, node_r=1.7):
    """Pointy-top hex lattice with a dot on every vertex, covering the card."""
    w = math.sqrt(3) * r
    lines, nodes = set(), set()
    row = 0
    y = -r
    while y < H + 2 * r:
        x0 = -w if row % 2 else -w / 2
        x = x0
        while x < W + w:
            p = hex_pts(x, y, r)
            for i in range(6):
                a = (round(p[i][0], 1), round(p[i][1], 1))
                b = (round(p[(i + 1) % 6][0], 1), round(p[(i + 1) % 6][1], 1))
                lines.add(tuple(sorted((a, b))))
                nodes.add(a)
            x += w
        y += 1.5 * r
        row += 1
    d = ''.join(f'M{a[0]} {a[1]}L{b[0]} {b[1]}' for a, b in lines)
    dots = ''.join(f'<circle cx="{x}" cy="{y}" r="{node_r}"/>' for x, y in nodes)
    return (f'<path d="{d}" stroke="{stroke}" stroke-width="{stroke_w}" fill="none"/>'
            f'<g fill="{node}">{dots}</g>')


def svg_inner(path, color=None):
    s = pathlib.Path(path).read_text()
    s = re.sub(r'<title>.*?</title>', '', s, flags=re.S)
    inner = re.search(r'<svg[^>]*>(.*)</svg>', s, flags=re.S).group(1)
    if color:
        inner = re.sub(r'(stroke|fill)="#[0-9A-Fa-f]{3,6}"', lambda m: f'{m.group(1)}="{color}"', inner)
    return inner


PHOSPHOR_SOCIAL_INNERS = {'discord': '<path d="M104,140a12,12,0,1,1-12-12A12,12,0,0,1,104,140Zm60-12a12,12,0,1,0,12,12A12,12,0,0,0,164,128Zm74.45,64.9-67,29.71a16.17,16.17,0,0,1-21.71-9.1l-8.11-22q-6.72.45-13.63.46t-13.63-.46l-8.11,22a16.18,16.18,0,0,1-21.71,9.1l-67-29.71a15.93,15.93,0,0,1-9.06-18.51L38,58A16.07,16.07,0,0,1,51,46.14l36.06-5.93a16.22,16.22,0,0,1,18.26,11.88l3.26,12.84Q118.11,64,128,64t19.4.93l3.26-12.84a16.21,16.21,0,0,1,18.26-11.88L205,46.14A16.07,16.07,0,0,1,218,58l29.53,116.38A15.93,15.93,0,0,1,238.45,192.9ZM232,178.28,202.47,62s0,0-.08,0L166.33,56a.17.17,0,0,0-.17,0l-2.83,11.14c5,.94,10,2.06,14.83,3.42A8,8,0,0,1,176,86.31a8.09,8.09,0,0,1-2.16-.3A172.25,172.25,0,0,0,128,80a172.25,172.25,0,0,0-45.84,6,8,8,0,1,1-4.32-15.4c4.82-1.36,9.78-2.48,14.82-3.42L89.83,56s0,0-.12,0h0L53.61,61.93a.17.17,0,0,0-.09,0L24,178.33,91,208a.23.23,0,0,0,.22,0L98,189.72a173.2,173.2,0,0,1-20.14-4.32A8,8,0,0,1,82.16,170,171.85,171.85,0,0,0,128,176a171.85,171.85,0,0,0,45.84-6,8,8,0,0,1,4.32,15.41A173.2,173.2,0,0,1,158,189.72L164.75,208a.22.22,0,0,0,.21,0Z"/>', 'x': '<path d="M214.75,211.71l-62.6-98.38,61.77-67.95a8,8,0,0,0-11.84-10.76L143.24,99.34,102.75,35.71A8,8,0,0,0,96,32H48a8,8,0,0,0-6.75,12.3l62.6,98.37-61.77,68a8,8,0,1,0,11.84,10.76l58.84-64.72,40.49,63.63A8,8,0,0,0,160,224h48a8,8,0,0,0,6.75-12.29ZM164.39,208,62.57,48h29L193.43,208Z"/>', 'github': '<path d="M208.31,75.68A59.78,59.78,0,0,0,202.93,28,8,8,0,0,0,196,24a59.75,59.75,0,0,0-48,24H124A59.75,59.75,0,0,0,76,24a8,8,0,0,0-6.93,4,59.78,59.78,0,0,0-5.38,47.68A58.14,58.14,0,0,0,56,104v8a56.06,56.06,0,0,0,48.44,55.47A39.8,39.8,0,0,0,96,192v8H72a24,24,0,0,1-24-24A40,40,0,0,0,8,136a8,8,0,0,0,0,16,24,24,0,0,1,24,24,40,40,0,0,0,40,40H96v16a8,8,0,0,0,16,0V192a24,24,0,0,1,48,0v40a8,8,0,0,0,16,0V192a39.8,39.8,0,0,0-8.44-24.53A56.06,56.06,0,0,0,216,112v-8A58.14,58.14,0,0,0,208.31,75.68ZM200,112a40,40,0,0,1-40,40H112a40,40,0,0,1-40-40v-8a41.74,41.74,0,0,1,6.9-22.48A8,8,0,0,0,80,73.83a43.81,43.81,0,0,1,.79-33.58,43.88,43.88,0,0,1,32.32,20.06A8,8,0,0,0,119.82,64h32.35a8,8,0,0,0,6.74-3.69,43.87,43.87,0,0,1,32.32-20.06A43.81,43.81,0,0,1,192,73.83a8.09,8.09,0,0,0,1,7.65A41.72,41.72,0,0,1,200,104Z"/>'}


def _apply_path_fill(inner, color):
    """Put explicit fill= directly on every <path> (Figma createNodeFromSvg can miss inherited <g fill>)."""
    def repl(m):
        tag = m.group(0)
        if 'fill=' in tag:
            return re.sub(r'fill="[^"]*"', f'fill="{color}"', tag)
        return tag[:-2] + f' fill="{color}"/>' if tag.endswith('/>') else tag[:-1] + f' fill="{color}">'
    return re.sub(r'<path\b[^>]*>', repl, inner)


def icon(name, x, y, size, color):
    inner = svg_inner(KIT / f'icons/regular/navy/{name}.svg')
    inner = _apply_path_fill(inner, color)
    s = size / 256
    return f'<g transform="translate({x:.2f} {y:.2f}) scale({s:.5f})" fill="{color}">{inner}</g>'


def brand_icon(name, cx, cy, size, color):
    inner = _apply_path_fill(PHOSPHOR_SOCIAL_INNERS[name], color)
    s = size / 256
    return f'<g transform="translate({cx - size / 2:.2f} {cy - size / 2:.2f}) scale({s:.5f})" fill="{color}">{inner}</g>'


LOGO_LIGHT = svg_inner(KIT / 'logos/horizontal/svg/light-bg.svg')   # viewBox 0 0 920 360
MARK_PATH = re.search(r'\sd="([^"]+)"', (KIT / 'logos/marks/svg/teal.svg').read_text()).group(1)  # 320x400


def photo_data_uri():
    im = Image.open(MEMBER['photo']).convert('RGB').crop(MEMBER['photo_crop']).resize((720, 720), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, 'JPEG', quality=90)
    return 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()


def qr_rects(data, x, y, size, color):
    qr = segno.make(data, error='m')
    m = list(qr.matrix)
    n = len(m)
    cell = size / n
    out = []
    for r, row in enumerate(m):
        for c, v in enumerate(row):
            if v:
                out.append(f'<rect x="{x + c * cell:.2f}" y="{y + r * cell:.2f}" '
                           f'width="{cell + 0.15:.2f}" height="{cell + 0.15:.2f}"/>')
    return f'<g fill="{color}">{"".join(out)}</g>'


FONT = "font-family=\"Geist, -apple-system, Helvetica, sans-serif\""
MONO = "font-family=\"'Geist Mono', ui-monospace, Menlo, monospace\""


def defs():
    return f'''<defs>
  <clipPath id="card"><rect width="{W}" height="{H}" rx="{RADIUS}"/></clipPath>
  <filter id="lift" x="-40%" y="-40%" width="180%" height="180%">
    <feDropShadow dx="0" dy="18" stdDeviation="22" flood-color="#070E2B" flood-opacity="0.28"/>
  </filter>
  <radialGradient id="halo" cx="50%" cy="45%" r="55%">
    <stop offset="0" stop-color="{PAPER}" stop-opacity="1"/>
    <stop offset="0.55" stop-color="{PAPER}" stop-opacity="0.82"/>
    <stop offset="1" stop-color="{PAPER}" stop-opacity="0"/>
  </radialGradient>
</defs>'''


# ------------------------------------------------------------------ FRONT
def front_svg():
    cx, cy, R = W / 2, 350, 150
    outer = hex_pts(cx, cy, R)
    ring = hex_pts(cx, cy, R - 12)
    inner = hex_pts(cx, cy, R - 19)
    logo_w = 196
    logo_s = logo_w / 920
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
{defs()}
<clipPath id="photo"><polygon points="{pts_str(inner)}"/></clipPath>
<g clip-path="url(#card)">
  <rect width="{W}" height="{H}" fill="{PAPER}"/>
  {lattice(34, '#CCD6D8', '#A7B4B8')}
  <ellipse cx="{cx}" cy="{cy + 10}" rx="300" ry="330" fill="url(#halo)"/>

  <!-- brand lockup -->
  <g transform="translate({cx - logo_w / 2:.2f} 46) scale({logo_s:.5f})">{LOGO_LIGHT}</g>

  <!-- hex centrepiece with portrait -->
  <polygon points="{pts_str(outer)}" fill="{NAVY}" filter="url(#lift)"/>
  <polygon points="{pts_str(ring)}" fill="none" stroke="{TURQ_L}" stroke-width="3"/>
  <image href="{photo_data_uri()}" x="{cx - R}" y="{cy - R}" width="{2 * R}" height="{2 * R}"
         preserveAspectRatio="xMidYMid slice" clip-path="url(#photo)"/>

  <!-- name + role -->
  <text x="{cx}" y="588" text-anchor="middle" {FONT} font-size="40" letter-spacing="-0.8" fill="{NAVY}">
    <tspan font-weight="400">{MEMBER['first']} </tspan><tspan font-weight="800">{MEMBER['last']}</tspan>
  </text>
  <text x="{cx}" y="622" text-anchor="middle" {FONT} font-size="17" font-weight="500" fill="{INK2}">{MEMBER['role']}</text>
  <g transform="translate({cx - 66} 644)">
    <rect width="132" height="30" rx="15" fill="{TEAL_AA}"/>
    <text x="66" y="20" text-anchor="middle" {MONO} font-size="12.5" font-weight="600" letter-spacing="1.6" fill="#FFFFFF">SEASON 7</text>
  </g>

  <!-- member band -->
  <rect y="742" width="{W}" height="{H - 742}" fill="{NAVY}"/>
  <rect y="742" width="{W}" height="4" fill="{TURQ_L}"/>
  <text x="48" y="784" {MONO} font-size="11" font-weight="500" letter-spacing="1.8" fill="#8FA6C9">MEMBER ID</text>
  <text x="48" y="814" {MONO} font-size="23" font-weight="600" letter-spacing="0.6" fill="#FFFFFF">{MEMBER['id']}</text>
  <text x="{W - 48}" y="784" text-anchor="end" {MONO} font-size="11" font-weight="500" letter-spacing="1.8" fill="#8FA6C9">VALID THROUGH</text>
  <text x="{W - 48}" y="814" text-anchor="end" {FONT} font-size="22" font-weight="700" fill="{TURQ_L}">{MEMBER['valid']}</text>
</g>
<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="{RADIUS}" fill="none" stroke="#D9DEDF"/>
</svg>'''


# ------------------------------------------------------------------ BACK
def back_svg():
    cx = W / 2
    tab = [(92, 0), (448, 0), (448, 160), (cx, 262), (92, 160)]
    mark_h = 54
    mark_s = mark_h / 400
    rows = [
        ('users-three', MEMBER['guild']),
        ('calendar-dots', MEMBER['since']),
        ('seal-check', MEMBER['status']),
        ('globe', MEMBER['site']),
        ('github', MEMBER['github']),
    ]
    row_svg = []
    y0 = 318
    for i, (ic, label) in enumerate(rows):
        y = y0 + i * 56
        row_svg.append(
            f'<circle cx="68" cy="{y}" r="19" fill="{NAVY}"/>'
            f'{brand_icon(ic, 68, y, 21, "#FFFFFF") if ic == "github" else icon(ic, 68 - 10.5, y - 10.5, 21, "#FFFFFF")}'
            f'<text x="102" y="{y + 6}" {FONT} font-size="17" font-weight="500" fill="{NAVY}">{label}</text>')
    socials = ''.join(
        f'<circle cx="{68 + i * 50}" cy="772" r="19" fill="none" stroke="{NAVY}" stroke-width="1.6"/>'
        f'{brand_icon(n, 68 + i * 50, 772, 19, NAVY)}'
        for i, n in enumerate(['discord', 'x', 'github']))
    qx, qy, qs = 372, 640, 120
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
{defs()}
<g clip-path="url(#card)">
  <rect width="{W}" height="{H}" fill="{PAPER}"/>
  {lattice(34, '#DCE3E4', '#C3CDD0', 0.9, 1.5)}
  <rect width="{W}" height="{H}" fill="{PAPER}" opacity="0.35"/>

  <!-- hex tab dropping from the top edge -->
  <polygon points="{pts_str(tab)}" fill="{NAVY}" filter="url(#lift)"/>
  <polyline points="{pts_str([(tab[2][0] - 12, tab[2][1] - 6), (cx, tab[3][1] - 13), (tab[4][0] + 12, tab[4][1] - 6)])}" fill="none" stroke="{TURQ_L}" stroke-width="3"/>
  <g transform="translate({cx - 320 * mark_s / 2:.2f} 30) scale({mark_s:.5f})"><path d="{MARK_PATH}" fill="{TURQ_L}"/></g>
  <text x="{cx}" y="126" text-anchor="middle" {FONT} font-size="27" letter-spacing="-0.4" fill="#FFFFFF">
    <tspan font-weight="400">Community </tspan><tspan font-weight="800">Member</tspan>
  </text>
  <text x="{cx}" y="154" text-anchor="middle" {MONO} font-size="11" font-weight="500" letter-spacing="1.8" fill="{TURQ_L}">TINKERING TOGETHER ON CARDANO</text>

  <!-- details -->
  {''.join(row_svg)}

  <!-- divider -->
  <line x1="48" y1="604" x2="{W - 48}" y2="604" stroke="#C9D2D4"/>

  <!-- left: find us + return note -->
  <text x="49" y="640" {MONO} font-size="11" font-weight="600" letter-spacing="1.8" fill="{TEAL_AA}">FIND US</text>
  <text x="49" y="672" {FONT} font-size="15" font-weight="500" fill="{INK2}">Open Spaces every week</text>
  <text x="49" y="694" {FONT} font-size="15" font-weight="500" fill="{INK2}">on Zoom &amp; Discord</text>
  {socials}

  <!-- right: QR -->
  <rect x="{qx - 12}" y="{qy - 12}" width="{qs + 24}" height="{qs + 24}" rx="14" fill="#FFFFFF" stroke="#D4DCDD"/>
  {qr_rects(MEMBER['verify_url'], qx, qy, qs, NAVY)}
  <text x="{qx + qs / 2}" y="{qy + qs + 34}" text-anchor="middle" {MONO} font-size="10.5" font-weight="600" letter-spacing="1.6" fill="{NAVY}">SCAN TO VERIFY</text>

  <!-- footer -->
  <rect y="{H - 30}" width="{W}" height="30" fill="{NAVY}"/>
  <text x="{cx}" y="{H - 11}" text-anchor="middle" {FONT} font-size="11" font-weight="500" fill="#B6C5E4">If found, please return to the Gimbalabs community · {MEMBER['site']}</text>
</g>
<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="{RADIUS}" fill="none" stroke="#D9DEDF"/>
</svg>'''


# ------------------------------------------------------------------ render
FONT_CSS = f'''
@font-face {{ font-family: Geist; src: url("file://{KIT}/fonts/Geist/Geist-Regular.ttf"); font-weight: 400; }}
@font-face {{ font-family: Geist; src: url("file://{KIT}/fonts/Geist/Geist-Medium.ttf"); font-weight: 500; }}
@font-face {{ font-family: Geist; src: url("file://{KIT}/fonts/Geist/Geist-SemiBold.ttf"); font-weight: 600; }}
@font-face {{ font-family: Geist; src: url("file://{KIT}/fonts/Geist/Geist-Bold.ttf"); font-weight: 700; }}
@font-face {{ font-family: Geist; src: url("file://{KIT}/fonts/Geist/Geist-ExtraBold.ttf"); font-weight: 800; }}
@font-face {{ font-family: 'Geist Mono'; src: url("file://{KIT}/fonts/GeistMono/GeistMono-Medium.ttf"); font-weight: 500; }}
@font-face {{ font-family: 'Geist Mono'; src: url("file://{KIT}/fonts/GeistMono/GeistMono-SemiBold.ttf"); font-weight: 600; }}
'''


def chrome(args):
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars',
                    '--virtual-time-budget=4000', *args],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def screenshot(svg, out_png):
    html = HERE / f'_{out_png.stem}.html'
    html.write_text(f'<!doctype html><html><head><style>{FONT_CSS} html,body{{margin:0;background:transparent}} svg{{display:block}}</style></head><body>{svg}</body></html>')
    chrome(['--force-device-scale-factor=3', f'--window-size={W},{H}', '--default-background-color=00000000',
            f'--screenshot={out_png}', f'file://{html}'])
    html.unlink()


def main():
    f, b = front_svg(), back_svg()
    (HERE / 'front.svg').write_text(f)
    (HERE / 'back.svg').write_text(b)
    screenshot(f, PREV / 'front.png')
    screenshot(b, PREV / 'back.png')

    # print PDF — two pages at exact CR80 size
    pdf_html = HERE / '_print.html'
    sized = lambda s: s.replace(f'width="{W}" height="{H}"', 'width="54mm" height="85.6mm"', 1)
    pdf_html.write_text(
        f'<!doctype html><html><head><style>{FONT_CSS} @page {{ size: 54mm 85.6mm; margin: 0 }} '
        f'html,body{{margin:0}} svg{{display:block;page-break-after:always}}</style></head>'
        f'<body>{sized(f)}{sized(b)}</body></html>')
    chrome(['--no-pdf-header-footer', f'--print-to-pdf={HERE / "gimbalabs-community-id-card-print.pdf"}', f'file://{pdf_html}'])
    pdf_html.unlink()

    # review mockup — both sides on a quiet ground
    mock = HERE / '_mock.html'
    mock.write_text(f'''<!doctype html><html><head><style>{FONT_CSS}
      html,body{{margin:0;width:1400px;height:1100px;background:#E9EEEE;display:flex;align-items:center;justify-content:center;gap:90px}}
      .c{{filter:drop-shadow(0 30px 40px rgba(7,14,43,.22))}}
    </style></head><body><div class="c">{f}</div><div class="c">{b}</div></body></html>''')
    chrome(['--force-device-scale-factor=2', '--window-size=1400,1100', f'--screenshot={PREV / "mockup.png"}', f'file://{mock}'])
    mock.unlink()
    for p in [HERE / 'front.svg', HERE / 'back.svg', PREV / 'front.png', PREV / 'back.png', PREV / 'mockup.png',
              HERE / 'gimbalabs-community-id-card-print.pdf']:
        print(f'  {p.relative_to(HERE)}  {p.stat().st_size:,} B')


if __name__ == '__main__':
    main()
