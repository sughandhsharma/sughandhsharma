"""Decorative rotating 3D bar chart as an animated SVG. Run: python scripts/bars3d.py"""
import math

H = [[1.0, 1.6, 1.2], [1.8, 2.6, 2.0], [1.4, 2.2, 3.2]]
N, W, HT, S = 36, 420, 300, 46
SHADE = ["#bf8700", "#8a6100", "#d29922", "#9a6700"]

def proj(x, y, z, a):
    rx = x * math.cos(a) - z * math.sin(a)
    rz = x * math.sin(a) + z * math.cos(a)
    return (W / 2 + rx * S, 215 + rz * S * 0.5 - y * S * 0.8), rz

def frame(t):
    a = t / N * math.tau
    bars = []
    for i in range(3):
        for k in range(3):
            cx, cz = (i - 1) * 1.1, (k - 1) * 1.1
            c = [(cx - .38, cz - .38), (cx + .38, cz - .38), (cx + .38, cz + .38), (cx - .38, cz + .38)]
            h = H[i][k]
            faces = []
            for f in range(4):
                p, q = c[f], c[(f + 1) % 4]
                pts = [proj(p[0], 0, p[1], a)[0], proj(q[0], 0, q[1], a)[0],
                       proj(q[0], h, q[1], a)[0], proj(p[0], h, p[1], a)[0]]
                depth = proj((p[0] + q[0]) / 2, 0, (p[1] + q[1]) / 2, a)[1]
                faces.append((depth, pts, SHADE[f]))
            faces.sort(key=lambda v: v[0])
            top = [proj(x, h, z, a)[0] for x, z in c]
            bars.append((proj(cx, 0, cz, a)[1], faces + [(0, top, "#ffd866")]))
    bars.sort(key=lambda v: v[0])
    return "".join(
        f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{col}"/>'
        for _, faces in bars for _, pts, col in faces)

out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{HT}" viewBox="0 0 {W} {HT}">',
       '<style>.f{visibility:hidden;animation:s 8s step-end infinite}'
       f'@keyframes s{{0%{{visibility:visible}}{100 / N:.3f}%{{visibility:hidden}}}}</style>']
for t in range(N):
    out.append(f'<g class="f" style="animation-delay:{t * 8 / N - 8:.3f}s">{frame(t)}</g>')
open("assets/bars3d.svg", "w").write("".join(out) + "</svg>")
