"""Build index.html for Before You Build from assets/coords.json and tools/page.template.html.
Usage: python3 tools/build_images.py && python3 tools/build_page.py
The route, camps and labels are drawn as real SVG type over the mountain image, never baked in.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
C = json.load(open(os.path.join(ROOT, 'assets', 'coords.json')))

STEPS = ['Jobs to be done', 'Competitive alternatives', 'Voice of the customer', 'Competitor analysis', 'Positioning', 'Brand identity']
SIDE = ['R', 'R', 'R', 'L', 'L', 'L']  # which side of the camp the label sits on

PEAK = ('M1.2 10.6 Q4.4 9.9 5.7 7.3 Q7.3 3.5 8.5 2.2 Q8.9 1.8 9.3 2.4 Q10.3 4.1 11.2 5.7 '
        'Q11.9 4.8 12.8 4 Q13.2 3.6 13.6 4.2 Q15.4 7.2 18.7 10.3')
PEAK2 = 'M7.6 4.4 Q8.4 4.8 9.1 4.5'


def smooth(pts):
    """Catmull-Rom through the points, as one cubic Bezier path."""
    p = [pts[0]] + pts + [pts[-1]]
    d = f'M{pts[0][0]:.1f} {pts[0][1]:.1f}'
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f' C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}'
    return d


def mark(x, y, k):
    """The name mark: italic word, then the peak in alpenglow."""
    word_w = 104 * k  # measured width of "Lina Debese" in Newsreader Italic at 23px
    return (f'<g class="mark"><text x="{x}" y="{y}" font-size="{23 * k:.0f}">Lina Debese</text>'
            f'<g transform="translate({x + word_w + 9 * k:.0f} {y - 9.5 * k:.1f}) scale({0.8 * k:.2f})" fill="none" '
            f'stroke-linecap="round" stroke-linejoin="round"><path d="{PEAK}" stroke-width="1.7"/>'
            f'<path d="{PEAK2}" stroke-width="1.3"/></g></g>')


def figure(name, title_block, k):
    f = C[name]
    W, H = f['W'], f['H']
    camps, summit, start = f['camps'], f['summit'], f['start']
    route = smooth([start] + camps + [summit])
    t = 9 * k  # tent half-width
    crop = ' preserveAspectRatio="xMidYMax slice"' if name == 'wide' else ''
    out = [f'<svg class="route route--{name}" viewBox="0 0 {W} {H}"{crop} role="img" '
           f'aria-label="Six camps on a route up a mountain, one for each step: '
           f'{", ".join(STEPS).lower()}. The summit is marked ready to build.">']
    out.append(f'<image href="assets/mountain-{name}.png" width="{W}" height="{H}"/>')
    out.append(f'<image class="glow" href="assets/glow-{name}.png" width="{W}" height="{H}"/>')
    out.append(title_block)
    out.append(f'<path class="route__case" d="{route}"/><path class="route__line" d="{route}"/>')
    out.append(f'<path class="route__climb" pathLength="1" d="{route}"/>')
    for i, (x, y) in enumerate(camps):
        out.append(f'<polygon class="tent" points="{x - t:.1f},{y + t * .8:.1f} {x + t:.1f},{y + t * .8:.1f} {x:.1f},{y - t:.1f}"/>')
        n, nm = i + 1, STEPS[i].upper()
        ly = y + 7 * k
        if SIDE[i] == 'R':
            out.append(f'<text class="lab" x="{x + 22 * k:.1f}" y="{ly:.1f}"><tspan class="num">{n}</tspan>'
                       f'<tspan class="nm" dx="{9 * k:.0f}">{nm}</tspan></text>')
        else:
            out.append(f'<text class="lab lab--l" x="{x - 22 * k:.1f}" y="{ly:.1f}"><tspan class="nm">{nm}</tspan>'
                       f'<tspan class="num" dx="{9 * k:.0f}">{n}</tspan></text>')
    sx, sy = summit
    out.append(f'<path class="flag" d="M{sx:.1f} {sy:.1f} v{-30 * k:.0f} l{17 * k:.0f} {6 * k:.0f} l{-17 * k:.0f} {6 * k:.0f}"/>')
    out.append(f'<text class="top" x="{sx + 24 * k:.1f}" y="{sy - 26 * k:.1f}"><tspan class="nm">READY TO BUILD</tspan></text>')
    out.append(mark(W * 0.075 if name == 'wide' else 108, H - (44 if name == 'wide' else 70), 1.25 if name == 'wide' else 1.9))
    out.append('</svg>')
    return '\n'.join(out)


wide_title = '<text class="ttl" x="112" y="232">Before</text><text class="ttl" x="112" y="350">you build</text>'
tall_title = '<text class="ttl" x="100" y="262">Before</text><text class="ttl" x="100" y="398">you build</text>'

# ---------- the wheel: an idea in the middle, six steps around it, what you leave with outside
import math
GETS = [('The job', "and a first cut of who it's for, your ICP"),
        ('Your real alternatives', 'including doing nothing'),
        ("Your customers' own words", 'real quotes, counted by person'),
        ('Your competitors', 'and the gap they leave'),
        ('Your positioning', 'your category, and who you are against'),
        ('Your name, voice and look', 'ready for an AI to build from')]
RAMP = ['#16255F', '#1C3283', '#233C9B', '#2B44A4', '#3A55B5', '#4A65C4']


def pt(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.sin(a), cy - r * math.cos(a)


def wheel(name, W, H, cx, cy, rin, rout, outer):
    o = [f'<svg class="wheel wheel--{name}" viewBox="0 0 {W} {H}" role="img" aria-label="A wheel. In the middle: '
         f'you come in with an idea. Around it, six steps: ' + ', '.join(s.lower() for s in STEPS) + f'. Outside, what each one leaves you with: '
         f'{"; ".join(g[0].lower() for g in GETS)}.">', '<defs>']
    rl = rout - 38  # baseline band for the curved labels
    for i in range(6):
        a1, a2 = i * 60 - 27, i * 60 + 27
        if i in (0, 1, 5):
            (x1, y1), (x2, y2) = pt(cx, cy, rl, a1), pt(cx, cy, rl, a2)
            o.append(f'<path id="{name}-arc{i}" d="M{x1:.1f} {y1:.1f} A{rl} {rl} 0 0 1 {x2:.1f} {y2:.1f}"/>')
        else:
            r2 = rl + 15
            (x1, y1), (x2, y2) = pt(cx, cy, r2, a2), pt(cx, cy, r2, a1)
            o.append(f'<path id="{name}-arc{i}" d="M{x1:.1f} {y1:.1f} A{r2} {r2} 0 0 0 {x2:.1f} {y2:.1f}"/>')
    o.append('</defs>')
    for i in range(6):
        a1, a2 = i * 60 - 28.4, i * 60 + 28.4
        (ox1, oy1), (ox2, oy2) = pt(cx, cy, rout, a1), pt(cx, cy, rout, a2)
        (ix1, iy1), (ix2, iy2) = pt(cx, cy, rin, a1), pt(cx, cy, rin, a2)
        o.append(f'<path fill="{RAMP[i]}" d="M{ox1:.1f} {oy1:.1f} A{rout} {rout} 0 0 1 {ox2:.1f} {oy2:.1f} '
                 f'L{ix2:.1f} {iy2:.1f} A{rin} {rin} 0 0 0 {ix1:.1f} {iy1:.1f} Z"/>')
        nx, ny = pt(cx, cy, (rin + rl) / 2 - 6, i * 60)
        o.append(f'<text class="w-num" x="{nx:.1f}" y="{ny:.1f}">{i + 1}</text>')
        o.append(f'<text class="w-lab"><textPath href="#{name}-arc{i}" startOffset="50%">{STEPS[i].upper()}</textPath></text>')
    o.append(f'<text class="w-in" x="{cx}" y="{cy - 34}">YOU COME IN WITH</text>')
    o.append(f'<text class="w-idea" x="{cx}" y="{cy + 34}">an idea</text>')
    if outer:
        o.append(f'<text class="w-out" x="{cx}" y="{cy - rout - 132}">AND YOU LEAVE WITH</text>')
        for i, (big, small) in enumerate(GETS):
            (lx1, ly1), (lx2, ly2) = pt(cx, cy, rout + 10, i * 60), pt(cx, cy, rout + 34, i * 60)
            o.append(f'<line class="w-lead" x1="{lx1:.1f}" y1="{ly1:.1f}" x2="{lx2:.1f}" y2="{ly2:.1f}"/>')
            if i == 0:
                x, y, anc = cx, cy - rout - 78, 'middle'
            elif i == 3:
                x, y, anc = cx, cy + rout + 74, 'middle'
            else:
                px, py = pt(cx, cy, rout + 48, i * 60)
                x, y, anc = px, py + 2, ('start' if i in (1, 2) else 'end')
            o.append(f'<text class="w-get" text-anchor="{anc}" x="{x:.1f}" y="{y:.1f}">{big}</text>')
            o.append(f'<text class="w-sub" text-anchor="{anc}" x="{x:.1f}" y="{y + 30:.1f}">{small}</text>')
    o.append('</svg>')
    return '\n'.join(o)


html = open(os.path.join(HERE, 'page.template.html')).read()
html = html.replace('<!--ROUTE_WIDE-->', figure('wide', wide_title, 1.0))
html = html.replace('<!--ROUTE_TALL-->', figure('tall', tall_title, 1.75))
html = html.replace('<!--WHEEL_WIDE-->', wheel('wide', 1560, 1060, 780, 545, 196, 380, True))
html = html.replace('<!--WHEEL_SMALL-->', wheel('small', 760, 760, 380, 380, 182, 362, False))
open(os.path.join(ROOT, 'index.html'), 'w').write(html)
print('index.html', len(html) // 1024, 'KB')
