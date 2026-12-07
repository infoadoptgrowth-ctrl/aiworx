"""Original illustrations for the contractor demonstration case studies.

Writes one SVG scene per trade to assets/img/contractors/<slug>.svg (1600x1200, subject centred so the
Work grid can crop it to anything from 16:11 to 4:5). Flat vector style in the AiWorx palette: night sky,
bone walls, lime accents. No text or logos in the artwork. Run: python3 scripts/contractor-art.py
"""
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'assets', 'img', 'contractors')
W, H = 1600, 1200

LIME, LEAF, FOREST = '#d4f905', '#7cb203', '#3e7600'
INK, NIGHT, PINE = '#0d0e10', '#08090a', '#16181b'
BONE, FOG, STONE, CLOUD = '#eeeee8', '#dcdcd3', '#75766f', '#ffffff'
ROOF, ROOF2, STEEL = '#2b3036', '#3b4148', '#9aa0a6'


def svg(body, sky=True, ground=None, glow=(1180, 300, 420)):
    gx, gy, gr = glow
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        '<defs>'
        '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d2329"/><stop offset="1" stop-color="#0d0e10"/></linearGradient>'
        f'<radialGradient id="glow"><stop offset="0" stop-color="{LIME}" stop-opacity=".22"/><stop offset="1" stop-color="{LIME}" stop-opacity="0"/></radialGradient>'
        f'<radialGradient id="lamp"><stop offset="0" stop-color="{LIME}" stop-opacity=".55"/><stop offset="1" stop-color="{LIME}" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3f3ee"/><stop offset="1" stop-color="#dcdcd3"/></linearGradient>'
        '<linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2f3a44"/><stop offset=".55" stop-color="#1b2128"/><stop offset="1" stop-color="#3a4752"/></linearGradient>'
        '<linearGradient id="lawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f4a1c"/><stop offset="1" stop-color="#1b2a10"/></linearGradient>'
        '<linearGradient id="conc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b9bab2"/><stop offset="1" stop-color="#8e8f88"/></linearGradient>'
        '<linearGradient id="floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a6f52"/><stop offset="1" stop-color="#5e4a36"/></linearGradient>'
        '</defs>',
    ]
    if sky:
        parts.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
        parts.append(f'<circle cx="{gx}" cy="{gy}" r="{gr}" fill="url(#glow)"/>')
    if ground:
        parts.append(ground)
    parts.append(body)
    parts.append('</svg>')
    return ''.join(parts)


def rect(x, y, w, h, fill, rx=0, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" {extra}/>'


def poly(pts, fill, extra=''):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{fill}" {extra}/>'


def line(x1, y1, x2, y2, stroke, w=4, extra=''):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" {extra}/>'


def circ(cx, cy, r, fill, extra=''):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" {extra}/>'


def window(x, y, w, h, lit=False, cross=True):
    s = rect(x - 8, y - 8, w + 16, h + 16, CLOUD, 4)
    s += rect(x, y, w, h, LIME if lit else 'url(#glass)', 2, 'opacity=".92"' if lit else '')
    if cross:
        s += line(x + w / 2, y, x + w / 2, y + h, CLOUD, 6) + line(x, y + h / 2, x + w, y + h / 2, CLOUD, 6)
    s += poly([(x + w * 0.12, y + h * 0.1), (x + w * 0.38, y + h * 0.1), (x + w * 0.12, y + h * 0.45)], CLOUD, 'opacity=".18"')
    return s


def lawn_ground(y):
    s = rect(0, y, W, H - y, 'url(#lawn)')
    for i in range(9):
        s += rect(0, y + 40 + i * 70, W, 34, '#ffffff', 0, 'opacity=".025"')
    return s


def tree(x, y, r, c=FOREST):
    return rect(x - 10, y, 20, r * 1.1, '#3a2c1f') + circ(x, y - r * 0.2, r, c) + circ(x - r * 0.55, y + r * 0.15, r * 0.7, c) + circ(x + r * 0.55, y + r * 0.1, r * 0.72, c) + circ(x - r * 0.25, y - r * 0.55, r * 0.35, LEAF, 'opacity=".35"')


def shrub(x, y, r, c=FOREST):
    return circ(x, y, r, c) + circ(x + r * 0.9, y + r * 0.15, r * 0.8, c) + circ(x - r * 0.85, y + r * 0.2, r * 0.75, c)


def person(x, y, s=1.0, shirt=LIME, pose='stand'):
    """A simple worker: hard hat, head, torso, legs. (x, y) = feet."""
    k = s
    p = ''
    p += rect(x - 22 * k, y - 120 * k, 18 * k, 120 * k, '#2a3138', 6)
    p += rect(x + 4 * k, y - 120 * k, 18 * k, 120 * k, '#2a3138', 6)
    p += rect(x - 30 * k, y - 230 * k, 60 * k, 120 * k, shirt, 18)
    p += rect(x - 30 * k, y - 175 * k, 60 * k, 12 * k, CLOUD, 0, 'opacity=".55"')
    arm = -40 if pose == 'reach' else 0
    p += f'<rect x="{x + 22 * k:.1f}" y="{y - 222 * k:.1f}" width="16" height="{100 * k:.1f}" rx="8" fill="{shirt}" transform="rotate({arm} {x + 30 * k:.1f} {y - 222 * k:.1f})"/>'
    p += rect(x - 40 * k, y - 222 * k, 16 * k, 96 * k, shirt, 8)
    p += circ(x, y - 258 * k, 26 * k, '#c99a74')
    p += f'<path d="M{x - 32 * k:.1f},{y - 262 * k:.1f} a32,30 0 0 1 {64 * k:.1f},0 z" fill="{BONE}"/>'
    p += rect(x - 38 * k, y - 266 * k, 76 * k, 8 * k, BONE, 4)
    return p


def house(cx, base, w, h, roof_h, wall='url(#wall)', roofc=ROOF, door=True, windows=True, lit=()):
    x0 = cx - w / 2
    s = poly([(x0 - 40, base - h), (cx, base - h - roof_h), (x0 + w + 40, base - h)], roofc)
    s += poly([(x0 - 40, base - h), (cx, base - h - roof_h), (cx, base - h - roof_h + 14), (x0 - 24, base - h + 2)], '#000', 'opacity=".18"')
    s += rect(x0, base - h, w, h, wall)
    for i in range(1, int(h / 28)):
        s += line(x0, base - h + i * 28, x0 + w, base - h + i * 28, '#000', 1.5, 'opacity=".05"')
    if windows:
        ww = w * 0.16
        for i, fx in enumerate((0.14, 0.7)):
            s += window(x0 + w * fx, base - h * 0.78, ww, h * 0.28, i in lit)
    if door:
        s += rect(cx - w * 0.07, base - h * 0.48, w * 0.14, h * 0.48, INK, 6)
        s += circ(cx + w * 0.04, base - h * 0.24, 6, LIME)
    return s


# ------------------------------------------------------------------ scenes
def roofing():
    b = ''
    # storm clouds clearing on the left
    b += circ(260, 230, 90, '#2a3138') + circ(360, 200, 110, '#2a3138') + circ(470, 240, 80, '#2a3138') + rect(180, 230, 360, 70, '#2a3138', 35)
    base, cx, w, h, rh = 1000, 800, 760, 360, 300
    x0 = cx - w / 2
    roof = [(x0 - 60, base - h), (cx, base - h - rh), (x0 + w + 60, base - h)]
    b += rect(x0, base - h, w, h, 'url(#wall)')
    for i in range(1, 13):
        b += line(x0, base - h + i * 28, x0 + w, base - h + i * 28, '#000', 1.5, 'opacity=".05"')
    b += poly(roof, ROOF)
    # shingle courses on the left half, bare decking with lime guide lines on the right
    for i in range(1, 11):
        t = i / 11
        y = base - h - rh * (1 - t)
        xl = cx - (cx - (x0 - 60)) * t
        b += line(xl, y, cx, y, ROOF2, 5)
        for j in range(int((cx - xl) / 46)):
            xx = xl + 20 + j * 46 + (i % 2) * 23
            if xx < cx - 4:
                b += line(xx, y, xx, y - rh / 11 + 4, '#1d2126', 2)
    b += poly([(cx, base - h - rh), (cx + 150, base - h - rh + 150 * rh / (w / 2 + 60)), (cx + 150, base - h), (cx, base - h)], '#c9a777', 'opacity=".0"')
    deck = [(cx + 4, base - h - rh + 6), (x0 + w + 60 - 4, base - h - 4), (cx + 230, base - h - 4), (cx + 4, base - h - rh + 260)]
    b += poly([(cx + 2, base - h - rh + 4), (x0 + w + 56, base - h - 2), (cx + 2, base - h - 2)], '#b58d5e')
    for i in range(1, 9):
        t = i / 9
        y = base - h - rh * (1 - t)
        xr = cx + (x0 + w + 60 - cx) * t
        b += line(cx + 4, y, xr - 4, y, LIME, 3, 'opacity=".75"')
    b += line(x0 - 60, base - h, cx, base - h - rh, INK, 10) + line(cx, base - h - rh, x0 + w + 60, base - h, INK, 10)
    b += rect(cx + 160, base - h - rh - 10, 60, 120, '#5a5f66')  # chimney
    b += window(x0 + 90, base - 270, 120, 150) + window(x0 + w - 210, base - 270, 120, 150, True)
    b += rect(cx - 55, base - 200, 110, 200, INK, 6) + circ(cx + 32, base - 100, 6, LIME)
    # ladder
    for side in (0, 70):
        b += line(x0 + w + 120 + side, base, x0 + w + 20 + side, base - h - 70, STEEL, 9)
    for i in range(1, 14):
        t = i / 14
        b += line(x0 + w + 120 - 100 * t, base - (h + 70) * t, x0 + w + 190 - 100 * t, base - (h + 70) * t, STEEL, 6)
    # roofer kneeling on the decking with a bundle of shingles
    b += person(cx + 300, base - h - 92, 0.62, LIME, 'reach')
    b += rect(cx + 120, base - h - 120, 90, 34, ROOF2, 4) + rect(cx + 120, base - h - 132, 90, 12, '#4a5058', 3)
    return svg(b, ground=lawn_ground(1000) + shrub(250, 1000, 60) + shrub(1360, 1005, 54))


def hvac():
    b = ''
    # house side wall with siding
    b += rect(820, 300, 780, 760, 'url(#wall)')
    for i in range(1, 28):
        b += line(820, 300 + i * 27, 1600, 300 + i * 27, '#000', 2, 'opacity=".07"')
    b += window(1180, 420, 200, 230, True)
    # concrete pad
    b += poly([(160, 1000), (1220, 1000), (1300, 1080), (90, 1080)], 'url(#conc)')
    # two condensers
    for x, w, hh in ((250, 380, 400), (700, 330, 340)):
        top = 1000 - hh
        b += rect(x, top, w, hh, '#c8cbc4', 14) + rect(x, top, w, 34, '#a9aca5', 10)
        for i in range(1, int(hh / 22)):
            b += line(x + 14, top + 40 + i * 20, x + w - 14, top + 40 + i * 20, '#8d9089', 3)
        cxf, cyf, r = x + w / 2, top + 18, w * 0.36
        b += f'<ellipse cx="{cxf:.1f}" cy="{cyf:.1f}" rx="{r:.1f}" ry="{r * 0.18:.1f}" fill="#2a2f35"/>'
        b += f'<ellipse cx="{cxf:.1f}" cy="{cyf:.1f}" rx="{r * 0.25:.1f}" ry="{r * 0.06:.1f}" fill="{LIME}"/>'
        b += rect(x + 24, top + 60, 70, 40, INK, 6) + circ(x + 44, top + 80, 8, LIME)
    # refrigerant lines into the wall
    b += f'<path d="M1030,820 C1030,700 980,690 880,690 L820,690" stroke="{INK}" stroke-width="22" fill="none"/>'
    b += f'<path d="M1030,820 C1030,700 980,690 880,690 L820,690" stroke="{STEEL}" stroke-width="10" fill="none"/>'
    b += f'<path d="M1000,800 C1000,730 960,720 880,720 L820,720" stroke="{INK}" stroke-width="14" fill="none"/>'
    # cool / heat badges
    for (bx, by, col) in ((460, 300, LIME), (900, 360, '#ff8a3d')):
        b += circ(bx, by, 64, INK) + circ(bx, by, 64, 'none', f'stroke="{col}" stroke-width="5"')
    for a in range(0, 180, 30):
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        b += line(460 - 36 * ca, 300 - 36 * sa, 460 + 36 * ca, 300 + 36 * sa, LIME, 6)
    b += f'<path d="M900,398 c-30,0 -42,-26 -30,-50 c6,14 16,16 20,8 c-6,-24 8,-40 22,-50 c-2,22 26,32 26,60 c0,20 -16,32 -38,32z" fill="#ff8a3d"/>'
    return svg(b, ground=lawn_ground(1060) + shrub(1460, 1060, 50), glow=(420, 280, 380))


def remodel():
    b = ''
    b += rect(0, 0, W, H, '#e7e6df')  # back wall
    b += rect(0, 0, W, H, 'url(#glow)', 0, 'opacity=".5"')
    # window with evening outside
    b += rect(620, 150, 360, 300, CLOUD, 6) + rect(636, 166, 328, 268, 'url(#sky)') + circ(900, 230, 80, 'url(#glow)')
    b += line(800, 166, 800, 434, CLOUD, 10)
    # upper cabinets
    for x in (120, 330, 1020, 1230):
        b += rect(x, 150, 200, 280, '#25343a', 8) + rect(x + 14, 164, 172, 252, '#2c3d44', 6) + rect(x + 160, 280, 10, 60, LIME, 4)
    # hood
    b += poly([(1040 - 300, 430), (1040 - 240, 330), (1040 - 160, 330), (1040 - 100, 430)], STEEL)
    # backsplash tiles
    for i in range(0, 1600, 60):
        for j in range(470, 600, 30):
            b += rect(i + (j // 30 % 2) * 30, j, 56, 26, CLOUD, 2, 'opacity=".55"')
    # countertop and base cabinets
    b += rect(0, 600, W, 34, '#f8f8f4') + rect(0, 634, W, 266, '#25343a')
    for x in range(30, 1600, 220):
        b += rect(x, 654, 200, 226, '#2c3d44', 6) + rect(x + 80, 680, 40, 8, LIME, 4)
    b += rect(760, 618, 140, 22, INK, 4)  # cooktop
    # floor
    b += poly([(0, 900), (W, 900), (W, H), (0, H)], 'url(#floor)')
    for i in range(1, 12):
        b += line(i * 150, 900, i * 150 - 200 + i * 30, H, '#000', 2, 'opacity=".15"')
    # island
    b += rect(380, 760, 840, 40, '#f8f8f4', 6) + rect(400, 800, 800, 250, '#d9d3c4', 8)
    for x in (430, 690, 950):
        b += rect(x, 830, 220, 190, '#cfc8b7', 6)
    # pendants
    for x in (560, 800, 1040):
        b += line(x, 0, x, 520, INK, 4) + circ(x, 580, 140, 'url(#lamp)') + f'<path d="M{x - 46},560 a46,46 0 0 1 92,0 z" fill="{INK}"/>' + rect(x - 14, 556, 28, 10, LIME, 4)
    # stools
    for x in (520, 760, 1000):
        b += rect(x - 50, 1000, 100, 22, INK, 10) + line(x - 34, 1022, x - 44, 1150, INK, 8) + line(x + 34, 1022, x + 44, 1150, INK, 8)
    return svg(b, sky=False)


def landscaping():
    b = ''
    b += house(1150, 640, 440, 220, 150, lit=(1,))
    b += tree(300, 560, 110) + tree(520, 600, 80, '#2f5a14') + tree(1480, 560, 100)
    g = lawn_ground(620)
    # mowing stripes in perspective
    for i in range(-6, 14):
        x1, x2 = 800 + i * 70, 800 + i * 210
        if i % 2 == 0:
            g += poly([(x1, 620), (x1 + 70, 620), (x2 + 210, H), (x2, H)], '#ffffff', 'opacity=".045"')
    b = g + b
    # curved stone path from the door
    stones = [(1150, 680, 50), (1110, 740, 58), (1040, 810, 66), (950, 890, 76), (850, 990, 86), (740, 1110, 98)]
    for (x, y, r) in stones:
        b += f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * 0.38:.1f}" fill="#b9bab2"/>'
    # patio pavers and raised bed
    b += poly([(120, 860), (520, 860), (600, 1060), (40, 1060)], '#9b9a90')
    for i in range(1, 6):
        b += line(120 - 16 * i, 860 + 40 * i, 520 + 16 * i, 860 + 40 * i, '#7d7c73', 3)
    b += rect(1180, 900, 380, 110, '#6b4a2f', 8) + rect(1180, 880, 380, 30, '#3a2a1c', 6)
    for i in range(9):
        x = 1210 + i * 40
        b += line(x, 890, x - 6, 840, LEAF, 5) + circ(x - 6, 834, 12, LIME if i % 2 else BONE)
    b += shrub(760, 640, 46) + shrub(1500, 650, 50)
    # mower
    b += rect(560, 1030, 150, 70, LIME, 14) + circ(585, 1104, 22, INK) + circ(690, 1104, 22, INK) + line(560, 1040, 470, 940, INK, 10) + line(450, 940, 490, 940, INK, 12)
    return svg(b, glow=(380, 260, 420))


def plumbing():
    b = ''
    b += rect(0, 0, W, H, '#e5e4dd')
    b += rect(0, 0, W, 300, '#d6d5cd')
    # counter + open sink cabinet
    b += rect(140, 300, 960, 40, '#f7f7f3') + rect(160, 340, 920, 700, '#2b3a40')
    b += rect(200, 380, 840, 640, '#11171a')
    b += rect(160, 340, 40, 700, '#34464d') + rect(1040, 340, 40, 700, '#34464d')
    # basin + tailpiece + P-trap in lime
    b += rect(420, 300, 400, 30, STEEL, 6)
    b += line(620, 330, 620, 520, STEEL, 34)
    b += f'<path d="M620,520 C620,640 760,640 760,560 L760,520" stroke="{LIME}" stroke-width="36" fill="none" stroke-linecap="round"/>'
    b += f'<path d="M760,520 L760,470 L1000,470" stroke="{STEEL}" stroke-width="30" fill="none"/>'
    b += rect(990, 440, 40, 60, '#5d636a', 6)
    # supply lines + shutoff valves
    for x, c in ((330, '#3b82f6'), (900, '#ef4444')):
        b += line(x, 1020, x, 700, '#c47f45', 16) + rect(x - 30, 680, 60, 30, c, 8) + f'<path d="M{x},680 C{x},560 {(620 + x) / 2},520 600,350" stroke="{STEEL}" stroke-width="10" fill="none"/>'
    # water heater on the right
    b += rect(1200, 320, 260, 720, '#cfd2cc', 40) + rect(1200, 320, 260, 60, '#b7bab4', 30)
    b += rect(1300, 260, 24, 70, '#c47f45') + rect(1350, 260, 24, 70, '#c47f45')
    b += rect(1250, 860, 160, 90, INK, 10) + circ(1290, 905, 18, LIME) + rect(1320, 895, 70, 20, '#2a3138', 6)
    b += rect(1230, 520, 200, 6, '#000', 0, 'opacity=".08"') + rect(1230, 700, 200, 6, '#000', 0, 'opacity=".08"')
    # floor + wrench + drops
    b += rect(0, 1040, W, 160, '#8f9088')
    b += f'<g transform="rotate(-18 520 1110)">{rect(380, 1090, 300, 36, "#5d636a", 18)}<path d="M680,1080 a50,50 0 1 1 0,56 l-24,0 l0,-56z" fill="#5d636a"/></g>'
    for (x, y, s) in ((760, 700, 1), (800, 780, 0.7), (720, 830, 0.55)):
        b += f'<path d="M{x},{y} c0,0 -{24 * s},{30 * s} -{24 * s},{48 * s} a{24 * s},{24 * s} 0 0 0 {48 * s},0 c0,-18 -{24 * s},-48 -{24 * s},-48z" fill="#5fb7ff" opacity=".85"/>'
    return svg(b, sky=False)


def concrete():
    b = ''
    b += house(1000, 620, 620, 250, 170, lit=(0,))
    b += rect(1180, 470, 220, 150, '#3a4048', 6)  # garage
    for i in range(1, 5):
        b += line(1180, 470 + i * 30, 1400, 470 + i * 30, '#2a2f35', 3)
    g = lawn_ground(620)
    # driveway in perspective
    g += poly([(1180, 620), (1400, 620), (1560, H), (620, H)], 'url(#conc)')
    # fresh pour section (darker, smooth) with screed and trowel arcs
    g += poly([(1060, 860), (1490, 860), (1560, H), (620, H)], '#7c7d76')
    for i in range(6):
        g += f'<path d="M{760 + i * 130},1150 a60,30 0 0 1 120,0" stroke="#9a9b94" stroke-width="4" fill="none"/>'
    # control joints
    for y in (720, 860):
        t = (y - 620) / (H - 620)
        g += line(1180 - 560 * t, y, 1400 + 160 * t, y, '#6b6c66', 4)
    b = g + b
    # forms (lime boards) and screed board
    b += line(1060, 860, 1490, 860, LIME, 10) + line(1060, 860, 620, H, LIME, 10)
    b += f'<g transform="rotate(-6 1000 960)">{rect(760, 950, 520, 22, "#c79a5a", 4)}</g>'
    # worker with bull float
    b += person(470, 1080, 0.85, LIME)
    b += line(500, 880, 860, 1010, STEEL, 8) + rect(840, 1000, 140, 22, '#5d636a', 6)
    # cones
    for x in (300, 1520):
        b += poly([(x - 34, 1100), (x + 34, 1100), (x, 990)], '#ff7a29') + rect(x - 22, 1040, 44, 14, CLOUD) + rect(x - 44, 1098, 88, 14, '#ff7a29', 4)
    b += tree(230, 540, 100) + shrub(700, 620, 40)
    return svg(b, glow=(320, 250, 400))


def electrical():
    b = ''
    b += rect(0, 0, W, H, '#e6e5de')
    for i in range(0, W, 120):
        b += line(i, 0, i, 1060, '#000', 1, 'opacity=".035"')
    # conduit up to a ceiling fixture
    b += f'<path d="M700,330 L700,150 L1150,150 L1150,250" stroke="{STEEL}" stroke-width="20" fill="none" stroke-linejoin="round"/>'
    b += circ(1150, 420, 260, 'url(#lamp)') + f'<path d="M1080,300 a70,70 0 0 1 140,0 z" fill="{INK}"/>' + circ(1150, 340, 46, LIME)
    for a in range(200, 345, 24):
        ca, sa = math.cos(math.radians(a)), -math.sin(math.radians(a))
        b += line(1150 + 70 * ca, 340 - 70 * sa * -1, 1150 + 110 * ca, 340 - 110 * sa * -1, LIME, 6, 'opacity=".9"')
    # open panel
    b += rect(470, 330, 460, 640, '#9aa0a6', 12) + rect(490, 350, 420, 600, '#2a2f35', 8)
    b += rect(670, 370, 60, 560, '#4a5058', 4)
    for i in range(12):
        y = 386 + i * 45
        for (x, flip) in ((530, 0), (740, 1)):
            on = (i * 3 + flip) % 7 == 2
            b += rect(x, y, 130, 34, '#e3e4df' if not on else LIME, 4)
            b += rect(x + (14 if not flip else 86), y + 9, 30, 16, INK, 3)
    b += f'<g transform="rotate(-8 1110 650)">{rect(960, 380, 260, 600, "#a6abb0", 10)}{rect(980, 400, 220, 560, "#b9bdc1", 8)}</g>'
    # outlet plate + switch
    b += rect(1320, 720, 110, 170, CLOUD, 10) + rect(1350, 750, 50, 40, '#d7d8d2', 8) + rect(1350, 810, 50, 40, '#d7d8d2', 8)
    b += rect(260, 640, 100, 160, CLOUD, 10) + rect(296, 680, 28, 80, '#d7d8d2', 6)
    b += rect(0, 1060, W, 140, '#7d7e77')
    # electrician
    b += person(1420, 1160, 0.95, LIME, 'reach')
    # tester
    b += f'<g transform="rotate(14 260 1000)">{rect(220, 900, 90, 160, "#ffcf33", 16)}{rect(236, 920, 58, 40, INK, 6)}{circ(265, 1010, 18, INK)}</g>'
    return svg(b, sky=False)


def garage():
    b = ''
    base = 960
    b += house(560, base, 520, 320, 200, lit=(1,))
    # garage wing with double sectional door, slightly open
    gx, gw, gh = 860, 640, 380
    b += poly([(gx - 30, base - gh), (gx + gw / 2, base - gh - 140), (gx + gw + 30, base - gh)], ROOF)
    b += rect(gx, base - gh, gw, gh, 'url(#wall)')
    dx, dw, dh = gx + 60, gw - 120, 300
    b += rect(dx - 14, base - dh - 14, dw + 28, dh + 14, CLOUD, 4)
    b += rect(dx, base - dh, dw, dh, INK)
    b += rect(dx, base - 70, dw, 70, '#2b3036')  # gap showing interior
    b += circ(dx + dw / 2, base - 40, 160, 'url(#lamp)', 'opacity=".7"')
    for i in range(4):
        y = base - dh + i * 58
        b += rect(dx, y, dw, 54, '#e9eae3') + rect(dx, y + 50, dw, 4, '#c5c7bf')
        for j in range(4):
            b += rect(dx + 18 + j * (dw - 36) / 4, y + 10, (dw - 36) / 4 - 18, 34, '#dcdcd3', 4)
    b += rect(dx, base - dh, dw, 54, '#e9eae3')
    for j in range(4):
        b += window(dx + 26 + j * (dw - 52) / 4, base - dh + 10, (dw - 52) / 4 - 22, 30, j == 3, False)
    # driveway
    g = lawn_ground(base)
    g += poly([(dx - 20, base), (dx + dw + 20, base), (dx + dw + 220, H), (dx - 220, H)], 'url(#conc)')
    b = g + b
    # remote with signal arcs
    b += rect(260, 1030, 90, 140, INK, 18) + circ(305, 1080, 18, LIME) + rect(285, 1115, 40, 12, '#3a3f45', 4)
    for r in (60, 95, 130):
        b += f'<path d="M{305 - r * 0.6:.1f},{1060 - r * 0.8:.1f} a{r},{r} 0 0 1 {r * 1.2:.1f},0" stroke="{LIME}" stroke-width="7" fill="none" opacity=".8"/>'
    b += tree(150, 860, 90) + shrub(1540, 960, 40)
    return svg(b, glow=(1300, 220, 420))


def painting():
    b = ''
    # wall half painted: old bone on the left, fresh forest green on the right
    b += rect(0, 0, W, 1000, '#e8e7e0') + rect(820, 0, 780, 1000, '#2f5a33')
    b += f'<path d="M820,0 L820,1000 L860,1000 C840,800 880,600 846,400 C830,250 870,120 850,0 Z" fill="#2f5a33"/>'
    b += rect(1280, 160, 220, 300, CLOUD, 6) + rect(1296, 176, 188, 268, '#e9eef0')
    b += rect(0, 960, W, 40, CLOUD)  # baseboard
    # roller on pole mid-stroke
    b += line(900, 980, 840, 420, '#c79a5a', 14)
    b += f'<g transform="rotate(-6 840 380)">{rect(740, 350, 200, 70, "#2f5a33", 30)}{rect(730, 340, 220, 14, "#5d636a", 6)}</g>'
    # drop cloth floor
    b += poly([(0, 1000), (W, 1000), (W, H), (0, H)], '#d2d1c8')
    for i in range(8):
        b += f'<path d="M{i * 220},1000 C{i * 220 + 60},1080 {i * 220 + 160},1060 {i * 220 + 220},1200" stroke="#bdbcb3" stroke-width="5" fill="none"/>'
    # tray and can
    b += poly([(400, 1060), (640, 1060), (600, 1120), (440, 1120)], '#5d636a') + poly([(420, 1066), (620, 1066), (590, 1104), (452, 1104)], '#2f5a33')
    b += rect(150, 960, 160, 190, STEEL, 12) + f'<ellipse cx="230" cy="962" rx="80" ry="18" fill="#2f5a33"/>' + rect(150, 1010, 160, 70, LIME)
    # step ladder
    b += line(1080, 1150, 1180, 640, STEEL, 12) + line(1280, 1150, 1180, 640, STEEL, 12)
    for i in range(1, 5):
        t = i / 5
        b += line(1080 + 100 * t, 1150 - 510 * t, 1280 - 100 * t, 1150 - 510 * t, STEEL, 8)
    b += rect(1140, 620, 80, 30, STEEL, 6)
    # tape line + swatch fan
    b += rect(0, 120, 820, 14, LIME, 0, 'opacity=".9"')
    for i, c in enumerate(('#2f5a33', '#3e7600', '#7cb203', '#d4f905')):
        b += f'<g transform="rotate({-30 + i * 14} 300 820)">{rect(280, 560, 60, 260, c, 10)}</g>'
    return svg(b, sky=False)


def restoration():
    b = ''
    b += rect(0, 0, W, H, '#e2e1d9')
    # water line stain on drywall, some lower drywall cut out for drying
    b += rect(0, 640, W, 360, '#cfcbbd')
    b += f'<path d="M0,640 C200,620 340,660 520,636 C700,612 860,664 1040,640 C1240,616 1400,660 1600,636 L1600,660 C1400,684 1240,640 1040,664 C860,688 700,636 520,660 C340,684 200,644 0,664 Z" fill="#a89f84" opacity=".7"/>'
    b += rect(980, 760, 520, 220, '#c9a777')
    for x in range(1000, 1500, 80):
        b += rect(x, 760, 16, 220, '#a8865a')
    # window
    b += window(220, 180, 300, 260)
    # flooring with reflective water puddle
    b += poly([(0, 1000), (W, 1000), (W, H), (0, H)], 'url(#floor)')
    b += f'<ellipse cx="620" cy="1100" rx="420" ry="60" fill="#5fb7ff" opacity=".35"/>' + f'<ellipse cx="560" cy="1090" rx="200" ry="20" fill="{CLOUD}" opacity=".35"/>'
    # air movers (snail fans)
    for (x, flip) in ((900, 1), (1260, -1)):
        b += f'<g transform="translate({x} 1050) scale({flip} 1)">'
        b += f'<path d="M-110,40 C-130,-80 -20,-150 70,-110 C140,-80 150,10 110,40 Z" fill="{LIME}"/>' + circ(0, -40, 56, INK) + circ(0, -40, 22, '#3a3f45') + rect(-120, 30, 240, 26, INK, 10)
        b += '</g>'
    # dehumidifier
    b += rect(1360, 620, 180, 300, '#cfd2cc', 20) + rect(1380, 650, 140, 50, INK, 8) + circ(1450, 675, 12, LIME)
    for i in range(6):
        b += rect(1385, 730 + i * 26, 130, 12, '#a6aaa3', 6)
    # moisture meter readings
    b += f'<g transform="rotate(-12 300 960)">{rect(240, 860, 120, 200, "#ffcf33", 18)}{rect(258, 880, 84, 60, INK, 8)}{rect(270, 900, 40, 20, LIME, 4)}{line(270, 1060, 260, 1110, STEEL, 6)}{line(330, 1060, 340, 1110, STEEL, 6)}</g>'
    return svg(b, sky=False)


def windows_doors():
    b = ''
    base = 1060
    b += rect(140, 160, 1320, base - 160, 'url(#wall)')
    for i in range(1, 32):
        b += line(140, 160 + i * 28, 1460, 160 + i * 28, '#000', 1.5, 'opacity=".05"')
    b += poly([(80, 170), (800, 20), (1520, 170)], ROOF)
    # large picture window (new, lime reflection) + double hung windows
    b += window(220, 300, 420, 320, False, False)
    b += poly([(240, 320), (420, 320), (240, 520)], LIME, 'opacity=".45"')
    b += rect(212, 640, 436, 18, CLOUD, 4)
    for x in (1000, 1240):
        b += window(x, 300, 160, 300)
    # front door with sidelights
    b += rect(700, 640, 400, base - 640, CLOUD, 4)
    b += rect(720, 660, 60, base - 670, 'url(#glass)', 4) + rect(1020, 660, 60, base - 670, 'url(#glass)', 4)
    b += rect(800, 660, 200, base - 660, FOREST, 6)
    b += rect(830, 700, 140, 150, '#356b00', 6) + rect(830, 880, 140, 150, '#356b00', 6)
    b += rect(970, 860, 12, 60, LIME, 4)
    b += circ(900, 560, 200, 'url(#lamp)', 'opacity=".6"') + rect(880, 580, 40, 50, INK, 8) + circ(900, 600, 10, LIME)
    # porch steps and planters
    b += rect(660, base, 480, 40, '#9b9a90') + rect(620, base + 40, 560, 40, '#8a8980')
    for x in (560, 1240):
        b += rect(x - 50, base - 80, 100, 90, INK, 10) + shrub(x, base - 110, 34)
    # installer carrying a window frame
    b += person(1440, 1160, 0.9, LIME)
    b += rect(1290, 860, 140, 200, 'none', 6, f'stroke="{CLOUD}" stroke-width="14"') + rect(1304, 874, 112, 172, 'url(#glass)', 4, 'opacity=".8"')
    return svg(b, ground=rect(0, 1100, W, 100, '#24361a'), glow=(900, 260, 460))


def fencing():
    b = ''
    b += house(1250, 640, 480, 240, 160, lit=(0,))
    b += tree(280, 520, 120) + tree(640, 560, 80, '#2f5a14')
    g = lawn_ground(640)
    b = g + b
    # wood privacy fence running in perspective from left-front to the back
    for i in range(26):
        t = i / 25
        x = 40 + 900 * t
        top = 560 + 120 * t
        bottom = 1150 - 380 * t
        wdt = 46 - 26 * t
        shade = '#b07f4c' if i % 2 else '#c48e57'
        b += rect(x, top, wdt, bottom - top, shade, 2)
    b += poly([(40, 640), (960, 750), (960, 770), (40, 670)], '#8a6038')  # rails
    b += poly([(40, 1000), (960, 870), (960, 890), (40, 1030)], '#8a6038')
    # gate with lime latch
    b += rect(980, 690, 150, 150, 'none', 0, f'stroke="#c48e57" stroke-width="12"') + line(980, 840, 1130, 690, '#c48e57', 10) + rect(1110, 750, 16, 40, LIME, 4)
    # white vinyl section on the right
    for i in range(7):
        x = 1160 + i * 62
        b += rect(x, 700, 54, 160, CLOUD, 4) + poly([(x, 700), (x + 27, 684), (x + 54, 700)], CLOUD)
    b += rect(1160, 730, 430, 12, '#e3e4df') + rect(1160, 820, 430, 12, '#e3e4df')
    # post-hole digger and new post
    b += rect(560, 960, 40, 220, '#9b6b3e', 4) + poly([(552, 960), (580, 940), (608, 960)], '#9b6b3e')
    b += line(700, 1180, 760, 880, STEEL, 9) + line(740, 1180, 780, 880, STEEL, 9) + rect(740, 860, 60, 30, LIME, 6)
    b += f'<ellipse cx="580" cy="1180" rx="80" ry="20" fill="#3a2c1f"/>'
    return svg(b, glow=(1150, 230, 420))


SCENES = {
    'roofing': roofing,
    'hvac': hvac,
    'home-remodeling': remodel,
    'landscaping': landscaping,
    'plumbing': plumbing,
    'concrete': concrete,
    'electrical': electrical,
    'garage-door': garage,
    'painting': painting,
    'water-damage-restoration': restoration,
    'window-door': windows_doors,
    'fencing': fencing,
}

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for slug, fn in SCENES.items():
        with open(os.path.join(OUT, f'{slug}.svg'), 'w') as f:
            f.write(fn())
    print('wrote', len(SCENES), 'scenes to', OUT)
