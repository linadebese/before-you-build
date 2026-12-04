"""Build index.html for Before You Build from assets/coords.json and tools/page.template.html.
Usage: python3 tools/build_images.py && python3 tools/build_page.py
The route, camps and labels are drawn as real SVG type over the mountain image, never baked in.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
C = json.load(open(os.path.join(ROOT, 'assets', 'coords.json')))

STEPS = ['The job', 'The alternatives', 'Their words', 'The rivals', 'The category', 'The references']
SIDE = ['R', 'R', 'L', 'L', 'L', 'L']  # which side of the camp the label sits on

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
    out = [f'<svg class="route route--{name}" viewBox="0 0 {W} {H}" role="img" '
           f'aria-label="Six camps on a route up a mountain, one for each step of the foundation: '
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
    out.append(f'<text class="top top--s" x="{sx + 24 * k:.1f}" y="{sy - 26 * k + 22 * k:.1f}">one page of decisions</text>')
    out.append(mark(W * 0.075 if name == 'wide' else 108, H - (44 if name == 'wide' else 70), 1.25 if name == 'wide' else 1.9))
    out.append('</svg>')
    return '\n'.join(out)


wide_title = ('<text class="kick" x="120" y="112">THE FOUNDATION · SIX STEPS · 90 MINUTES OF TALKING</text>'
              '<text class="ttl" x="112" y="240">Before</text><text class="ttl" x="112" y="358">you build</text>')
tall_title = ('<text class="kick" x="108" y="150">THE FOUNDATION · SIX STEPS · 90 MINUTES</text>'
              '<text class="ttl" x="100" y="300">Before</text><text class="ttl" x="100" y="436">you build</text>'
              '<text class="sub" x="108" y="508">Six decisions to make before the first screen.</text>')

html = open(os.path.join(HERE, 'page.template.html')).read()
html = html.replace('<!--ROUTE_WIDE-->', figure('wide', wide_title, 1.0))
html = html.replace('<!--ROUTE_TALL-->', figure('tall', tall_title, 1.75))
open(os.path.join(ROOT, 'index.html'), 'w').write(html)
print('index.html', len(html) // 1024, 'KB')
