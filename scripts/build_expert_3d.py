#!/usr/bin/env python3
"""Generate mathematically projected 3D SVG stages (terrain mesh, icosahedron, torus, tesseract, exploded isometric stack, orbital constellation, connect HUD)."""

from html import escape
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

MONO = "'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Helvetica, Arial, sans-serif"


def txt(x: float, y: float, text: str, **attrs: object) -> str:
    defaults = {"font-family": SANS, "font-size": "13"}
    defaults.update({k.replace("_", "-"): str(v) for k, v in attrs.items()})
    s = " ".join(f'{k}="{v}"' for k, v in defaults.items())
    return f'<text x="{x:.1f}" y="{y:.1f}" {s}>{escape(text)}</text>'


def rot3(p, rx, ry, rz):
    x, y, z = p
    # rotate X
    cx, sx = math.cos(rx), math.sin(rx)
    y, z = y * cx - z * sx, y * sx + z * cx
    # rotate Y
    cy, sy = math.cos(ry), math.sin(ry)
    x, z = x * cy + z * sy, -x * sy + z * cy
    # rotate Z
    cz, sz = math.cos(rz), math.sin(rz)
    x, y = x * cz - y * sz, x * sz + y * cz
    return (x, y, z)


def proj(p, cx, cy, scale=120.0, cam_d=4.5):
    x, y, z = p
    f = cam_d / (cam_d - z)
    return (cx + x * f * scale, cy - y * f * scale, z)


def lerp_hex(c1: str, c2: str, t: float) -> str:
    t = max(0.0, min(1.0, t))
    r1, g1, b1 = int(c1[1:3], 16), int(c1[3:5], 16), int(c1[5:7], 16)
    r2, g2, b2 = int(c2[1:3], 16), int(c2[3:5], 16), int(c2[5:7], 16)
    r = int(r1 + (r2 - r1) * t)
    g = int(g1 + (g2 - g1) * t)
    b = int(b1 + (b2 - b1) * t)
    return f"#{r:02x}{g:02x}{b:02x}"


def build_topology() -> str:
    """True 3D perspective-projected Gaussian heightmap terrain mesh with painter's algorithm."""
    w, h = 1000, 390
    nx, ny = 24, 16
    peaks = [
        (-1.15, 0.35, 1.35, 0.42, "WEB SEC", "#ff5c8a", "OWASP · Burp · ffuf"),
        (-0.22, -0.35, 1.12, 0.44, "FORENSICS", "#f2c94c", "PCAP · Wireshark · OSINT"),
        (0.55, 0.38, 1.28, 0.44, "LOCAL AI", "#58d5f5", "Ollama · RAG · OCR"),
        (1.25, -0.25, 1.05, 0.40, "3D & WEB", "#a6e22e", "Three.js · 4D WebGL · TS"),
    ]

    def height(x: float, y: float) -> float:
        z = 0.06 * math.sin(x * 2.2) * math.cos(y * 2.2)
        for px, py, amp, sig, *_ in peaks:
            d2 = (x - px) ** 2 + (y - py) ** 2
            z += amp * math.exp(-d2 / (2 * sig * sig))
        return z

    rx, ry, rz = -0.92, 0.0, 0.30
    xs = [-2.0 + 4.0 * i / nx for i in range(nx + 1)]
    ys = [-1.2 + 2.4 * j / ny for j in range(ny + 1)]

    grid = []
    for j, y in enumerate(ys):
        row = []
        for i, x in enumerate(xs):
            z = height(x, y)
            rp = rot3((x, y, z * 0.85 - 0.15), rx, ry, rz)
            row.append((proj(rp, 500, 266, scale=168, cam_d=5.8), z))
        grid.append(row)

    quads = []
    for j in range(ny):
        for i in range(nx):
            p00, z00 = grid[j][i]
            p10, z10 = grid[j][i + 1]
            p11, z11 = grid[j + 1][i + 1]
            p01, z01 = grid[j + 1][i]
            depth = (p00[2] + p10[2] + p11[2] + p01[2]) / 4
            avg_z = (z00 + z10 + z11 + z01) / 4
            quads.append((depth, avg_z, p00, p10, p11, p01))

    quads.sort(key=lambda q: q[0])  # painter's algorithm: far -> near
    polys = []
    for _, az, p00, p10, p11, p01 in quads:
        t = max(0.0, min(1.0, (az + 0.05) / 1.35))
        if t < 0.35:
            fill = lerp_hex("#0a101f", "#122a44", t / 0.35)
            stroke = lerp_hex("#1c2b45", "#2c6b94", t / 0.35)
        elif t < 0.7:
            fill = lerp_hex("#122a44", "#1b4b66", (t - 0.35) / 0.35)
            stroke = lerp_hex("#2c6b94", "#58d5f5", (t - 0.35) / 0.35)
        else:
            fill = lerp_hex("#1b4b66", "#2c5f48", (t - 0.7) / 0.3)
            stroke = lerp_hex("#58d5f5", "#a6e22e", (t - 0.7) / 0.3)
        pts = f"{p00[0]:.1f},{p00[1]:.1f} {p10[0]:.1f},{p10[1]:.1f} {p11[0]:.1f},{p11[1]:.1f} {p01[0]:.1f},{p01[1]:.1f}"
        polys.append(f'<polygon points="{pts}" fill="{fill}" fill-opacity="0.88" stroke="{stroke}" stroke-width="0.65" stroke-opacity="0.82" />')

    # Beacon pins floating above the 4 Gaussian peaks
    beacons = []
    for idx, (px, py, amp, _, label, color, sub) in enumerate(peaks):
        pz = height(px, py)
        rp = rot3((px, py, pz * 0.85 - 0.15), rx, ry, rz)
        sx, sy, _ = proj(rp, 500, 266, scale=168, cam_d=5.8)
        top_y = max(72, sy - (58 if idx % 2 == 0 else 78))
        beacons.append(
            f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{sx:.1f}" y2="{top_y + 18:.1f}" stroke="{color}" stroke-width="1.2" stroke-dasharray="3 3" opacity="0.85" />'
            f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="4.5" fill="{color}" />'
            f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="9" fill="{color}" opacity="0.22" />'
            f'<rect x="{sx - 68:.1f}" y="{top_y - 18:.1f}" width="136" height="36" rx="9" fill="#0b101b" fill-opacity="0.94" stroke="{color}" stroke-opacity="0.78" stroke-width="1.1" />'
            + txt(sx, top_y - 3, label, font_family=MONO, font_size="10.5", font_weight="700", fill=color, text_anchor="middle", letter_spacing="0.08em")
            + txt(sx, top_y + 11, sub, font_size="9.5", fill="#9aa7bd", text_anchor="middle")
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="3D Projected Skill Topology Heightmap">
  <defs>
    <clipPath id="tClip"><rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" /></clipPath>
    <linearGradient id="tBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#070a12" />
      <stop offset="65%" stop-color="#0b1323" />
      <stop offset="100%" stop-color="#070a12" />
    </linearGradient>
    <radialGradient id="tHalo" cx="50%" cy="62%" r="48%">
      <stop offset="0%" stop-color="#58d5f5" stop-opacity="0.16" />
      <stop offset="100%" stop-color="#58d5f5" stop-opacity="0" />
    </radialGradient>
  </defs>
  <g clip-path="url(#tClip)">
    <rect width="{w}" height="{h}" fill="url(#tBg)" />
    <rect width="{w}" height="{h}" fill="url(#tHalo)" />
    {txt(40, 38, "3D SKILL TOPOLOGY  ·  GAUSSIAN HEIGHTMAP MESH", font_family=MONO, font_size="11.5", font_weight="700", fill="#58d5f5", letter_spacing="0.12em")}
    {txt(w - 40, 38, "PAINTER SORTED  ·  384 POLYGONS  ·  Z = ΣA·exp(-r²/2σ²)", font_family=MONO, font_size="10", fill="#6e7c94", text_anchor="end", letter_spacing="0.04em")}
    {"".join(polys)}
    {"".join(beacons)}
    {txt(40, h - 18, "CAM [rx=52.7° rz=-18.3°]  FOV 48°", font_family=MONO, font_size="9.5", fill="#556278")}
    {txt(w - 40, h - 18, "ELEVATION: EXPERTISE INTENSITY", font_family=MONO, font_size="9.5", fill="#556278", text_anchor="end")}
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="#243044" stroke-width="1.4" />
</svg>
'''


def build_exploded_stack() -> str:
    """Apple/Stripe-style true exploded isometric 4-layer software & security architecture."""
    w, h = 1000, 412
    cx = 340
    # 4 layers bottom -> top
    layers = [
        (308, "#ff5c8a", "L1 · KERNEL & NETSEC", "Python Sockets · Raw PCAP · Burp · Nmap · Kali · C/C++", "LOW-LEVEL & OFFENSIVE OPS"),
        (242, "#f2c94c", "L2 · DATA & EVIDENCE", "DuckDB Columnar · Neon Postgres · SQLite · Evidence Graphs", "PERSISTENCE & FORENSICS"),
        (176, "#58d5f5", "L3 · API & AI ENGINE", "FastAPI · Flask · Ollama (WhiteRabbit Neo) · Groq LPU · OCR", "INFERENCE & BACKEND"),
        (110, "#a6e22e", "L4 · UI & 3D WEBGL", "React 18 · Next.js · Three.js · 4D WebGL · Tailwind CSS", "EXPERIENCE & INTERFACES"),
    ]
    dw, dh, thick = 195, 58, 12

    parts = []
    # Vertical laser guide rods connecting corners
    for dx, dy in [(-dw + 28, 0), (dw - 28, 0), (0, -dh + 12), (0, dh - 12)]:
        parts.append(
            f'<line x1="{cx + dx:.1f}" y1="{layers[0][0] + dy:.1f}" x2="{cx + dx:.1f}" y2="{layers[-1][0] + dy:.1f}" '
            f'stroke="#58d5f5" stroke-width="0.9" stroke-opacity="0.28" stroke-dasharray="4 4" />'
        )

    for i, (ly, acc, title, stack, role) in enumerate(layers):
        top = f"{cx},{ly - dh} {cx + dw},{ly} {cx},{ly + dh} {cx - dw},{ly}"
        left = f"{cx - dw},{ly} {cx},{ly + dh} {cx},{ly + dh + thick} {cx - dw},{ly + thick}"
        right = f"{cx + dw},{ly} {cx},{ly + dh} {cx},{ly + dh + thick} {cx + dw},{ly + thick}"
        parts.append(f'<polygon points="{left}" fill="{acc}" fill-opacity="0.16" stroke="{acc}" stroke-opacity="0.55" stroke-width="0.9" />')
        parts.append(f'<polygon points="{right}" fill="{acc}" fill-opacity="0.09" stroke="{acc}" stroke-opacity="0.45" stroke-width="0.9" />')
        parts.append(f'<polygon points="{top}" fill="#0c1322" fill-opacity="0.82" stroke="{acc}" stroke-width="1.4" stroke-opacity="0.9" />')
        # Subtle inner isometric grid lines
        parts.append(f'<line x1="{cx - dw * 0.5:.1f}" y1="{ly - dh * 0.5:.1f}" x2="{cx + dw * 0.5:.1f}" y2="{ly + dh * 0.5:.1f}" stroke="{acc}" stroke-opacity="0.2" stroke-width="0.8" />')
        parts.append(f'<line x1="{cx + dw * 0.5:.1f}" y1="{ly - dh * 0.5:.1f}" x2="{cx - dw * 0.5:.1f}" y2="{ly + dh * 0.5:.1f}" stroke="{acc}" stroke-opacity="0.2" stroke-width="0.8" />')
        # Label inside diamond
        parts.append(txt(cx, ly + 4, f"LAYER 0{i + 1}", font_family=MONO, font_size="10.5", font_weight="700", fill=acc, text_anchor="middle", letter_spacing="0.1em"))

        # Callout line to right spec column
        tx = 588
        parts.append(f'<line x1="{cx + dw + 6}" y1="{ly}" x2="{tx - 16}" y2="{ly}" stroke="{acc}" stroke-width="1.1" stroke-opacity="0.65" />')
        parts.append(f'<circle cx="{cx + dw + 6}" cy="{ly}" r="3" fill="{acc}" />')
        parts.append(f'<rect x="{tx - 12}" y="{ly - 26}" width="382" height="52" rx="10" fill="#0d1322" stroke="{acc}" stroke-opacity="0.42" stroke-width="1.1" />')
        parts.append(txt(tx + 4, ly - 6, title, font_family=MONO, font_size="11.5", font_weight="700", fill=acc, letter_spacing="0.06em"))
        parts.append(txt(tx + 356, ly - 6, role, font_family=MONO, font_size="9", fill="#6e7c94", text_anchor="end"))
        parts.append(txt(tx + 4, ly + 15, stack, font_size="11.5", fill="#c8d3e3"))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Exploded 3D Isometric Systems Stack">
  <defs>
    <clipPath id="exClip"><rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" /></clipPath>
    <linearGradient id="exBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#070a12" />
      <stop offset="50%" stop-color="#0d1122" />
      <stop offset="100%" stop-color="#070a12" />
    </linearGradient>
    <radialGradient id="exGlow" cx="34%" cy="50%" r="42%">
      <stop offset="0%" stop-color="#58d5f5" stop-opacity="0.14" />
      <stop offset="100%" stop-color="#58d5f5" stop-opacity="0" />
    </radialGradient>
  </defs>
  <g clip-path="url(#exClip)">
    <rect width="{w}" height="{h}" fill="url(#exBg)" />
    <rect width="{w}" height="{h}" fill="url(#exGlow)" />
    {txt(40, 38, "SYSTEMS ARCHITECTURE  ·  EXPLODED ISOMETRIC STACK", font_family=MONO, font_size="11.5", font_weight="700", fill="#a6e22e", letter_spacing="0.12em")}
    {txt(w - 40, 38, "4 FLOATING PLANES  ·  FULL-STACK + SEC", font_family=MONO, font_size="10", fill="#6e7c94", text_anchor="end", letter_spacing="0.06em")}
    {"".join(parts)}
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="#243044" stroke-width="1.4" />
</svg>
'''


def _wire_torus(cx: float, cy: float, color: str) -> str:
    R, r = 0.85, 0.34
    nu, nv = 22, 10
    rx, ry, rz = 0.65, 0.45, 0.15
    edges = []
    pts = []
    for i in range(nu):
        u = 2 * math.pi * i / nu
        row = []
        for j in range(nv):
            v = 2 * math.pi * j / nv
            p = ((R + r * math.cos(v)) * math.cos(u), (R + r * math.cos(v)) * math.sin(u), r * math.sin(v))
            row.append(proj(rot3(p, rx, ry, rz), cx, cy, scale=66, cam_d=4.2))
        pts.append(row)
    for i in range(nu):
        for j in range(nv):
            a = pts[i][j]
            b = pts[(i + 1) % nu][j]
            c = pts[i][(j + 1) % nv]
            for p1, p2 in ((a, b), (a, c)):
                z = (p1[2] + p2[2]) / 2
                op = max(0.12, min(0.9, 0.48 + z * 0.35))
                edges.append((z, f'<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}" stroke="{color}" stroke-width="0.9" stroke-opacity="{op:.2f}" />'))
    edges.sort(key=lambda e: e[0])
    return "".join(s for _, s in edges)


def _wire_icosahedron(cx: float, cy: float, color: str) -> str:
    phi = (1 + math.sqrt(5)) / 2
    raw_v = [
        (-1, phi, 0), (1, phi, 0), (-1, -phi, 0), (1, -phi, 0),
        (0, -1, phi), (0, 1, phi), (0, -1, -phi), (0, 1, -phi),
        (phi, 0, -1), (phi, 0, 1), (-phi, 0, -1), (-phi, 0, 1),
    ]
    verts = []
    for p in raw_v:
        ln = math.sqrt(sum(c * c for c in p))
        np_ = tuple(c / ln for c in p)
        verts.append(proj(rot3(np_, 0.55, 0.85, 0.2), cx, cy, scale=76, cam_d=4.0))
    # Build edges where original distance == 2/len
    edges = []
    for i in range(len(raw_v)):
        for j in range(i + 1, len(raw_v)):
            d2 = sum((raw_v[i][k] - raw_v[j][k]) ** 2 for k in range(3))
            if abs(d2 - 4.0) < 0.05:
                p1, p2 = verts[i], verts[j]
                z = (p1[2] + p2[2]) / 2
                op = max(0.18, min(0.95, 0.52 + z * 0.42))
                edges.append((z, f'<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}" stroke="{color}" stroke-width="1.25" stroke-opacity="{op:.2f}" />'))
    edges.sort(key=lambda e: e[0])
    nodes = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{2.4 + max(0, z) * 1.4:.1f}" fill="{color}" opacity="{max(0.3, min(1, 0.65 + z * 0.4)):.2f}" />' for x, y, z in verts)
    return "".join(s for _, s in edges) + nodes


def _wire_tesseract(cx: float, cy: float, color: str) -> str:
    # 4D hypercube (16 vertices, 32 edges) projected 4D->3D->2D
    raw4 = [(x, y, z, w4) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1) for w4 in (-1, 1)]
    pts = []
    for x, y, z, w4 in raw4:
        # Rotate XW plane then ZW
        c1, s1 = math.cos(0.55), math.sin(0.55)
        x, w4 = x * c1 - w4 * s1, x * s1 + w4 * c1
        c2, s2 = math.cos(0.35), math.sin(0.35)
        z, w4 = z * c2 - w4 * s2, z * s2 + w4 * c2
        f4 = 2.6 / (2.6 - w4 * 0.55)
        p3 = (x * f4 * 0.65, y * f4 * 0.65, z * f4 * 0.65)
        pts.append(proj(rot3(p3, 0.42, 0.58, 0.08), cx, cy - 10, scale=60, cam_d=4.4))
    edges = []
    for i in range(16):
        for j in range(i + 1, 16):
            if sum(raw4[i][k] != raw4[j][k] for k in range(4)) == 1:
                p1, p2 = pts[i], pts[j]
                z = (p1[2] + p2[2]) / 2
                op = max(0.18, min(0.92, 0.5 + z * 0.4))
                edges.append((z, f'<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}" stroke="{color}" stroke-width="1.15" stroke-opacity="{op:.2f}" />'))
    edges.sort(key=lambda e: e[0])
    nodes = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.1" fill="{color}" opacity="0.85" />' for x, y, _ in pts)
    return "".join(s for _, s in edges) + nodes


def build_geometry() -> str:
    w, h = 1000, 316
    boxes = [
        (40, "#58d5f5", "TORUS MESH", "u,v ∈ [0,2π] · 220 quads", _wire_torus),
        (354, "#a6e22e", "ICOSAHEDRON CORE", "φ = (1+√5)/2 · 12V / 30E", _wire_icosahedron),
        (668, "#bc8cff", "4D TESSERACT", "ℝ⁴ → ℝ³ → ℝ² · 16V / 32E", _wire_tesseract),
    ]
    parts = []
    for x, acc, label, eq, fn in boxes:
        parts.append(f'<rect x="{x}" y="62" width="292" height="214" rx="14" fill="#0b111e" stroke="{acc}" stroke-opacity="0.38" stroke-width="1.2" />')
        parts.append(f'<circle cx="{x + 146}" cy="156" r="68" fill="{acc}" opacity="0.06" />')
        parts.append(fn(x + 146, 156, acc))
        parts.append(txt(x + 146, 246, label, font_family=MONO, font_size="11", font_weight="700", fill=acc, text_anchor="middle", letter_spacing="0.1em"))
        parts.append(txt(x + 146, 263, eq, font_family=MONO, font_size="9.5", fill="#7d8ba3", text_anchor="middle"))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Mathematical 3D Polyhedra and Shader Projection HUD">
  <defs>
    <clipPath id="gClip"><rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" /></clipPath>
    <linearGradient id="gBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#070a12" />
      <stop offset="50%" stop-color="#0d1322" />
      <stop offset="100%" stop-color="#070a12" />
    </linearGradient>
  </defs>
  <g clip-path="url(#gClip)">
    <rect width="{w}" height="{h}" fill="url(#gBg)" />
    {txt(40, 38, "COMPUTATIONAL 3D  ·  LIVE PROJECTION MATH", font_family=MONO, font_size="11.5", font_weight="700", fill="#f2c94c", letter_spacing="0.12em")}
    {txt(w - 40, 38, "PURE PYTHON → SVG  ·  ZERO WEBGL RUNTIME", font_family=MONO, font_size="10", fill="#6e7c94", text_anchor="end", letter_spacing="0.06em")}
    {"".join(parts)}
    {txt(40, h - 18, "MAT4X4_PERSP  |  DEPTH_SORT: PAINTER  |  HAND-COMPUTED VERTICES", font_family=MONO, font_size="9.5", fill="#556278")}
    {txt(w - 40, h - 18, "BUILD: scripts/build_expert_3d.py", font_family=MONO, font_size="9.5", fill="#556278", text_anchor="end")}
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="#243044" stroke-width="1.4" />
</svg>
'''


def build_orbit() -> str:
    """3D tilted orbital constellation of Ritzz-09 projects around a glowing core."""
    w, h = 1000, 376
    cx, cy = 500, 198
    orbits = [
        (175, 58, -14, "#a6e22e", [(0.15, "ECHO"), (3.55, "Findra")]),
        (280, 92, 11, "#58d5f5", [(0.85, "FloatChat"), (2.68, "Slythexa"), (4.55, "CredVault")]),
        (392, 124, -6, "#bc8cff", [(0.12, "Museum of Almost"), (1.82, "Aizen"), (3.55, "Life-XP"), (5.18, "Codi Craft")]),
    ]
    rings_back = []
    rings_front = []
    nodes = []
    for rx, ry, rot_deg, col, items in orbits:
        ang = math.radians(rot_deg)
        rings_back.append(
            f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{col}" stroke-width="1.1" '
            f'stroke-opacity="0.32" stroke-dasharray="4 5" transform="rotate({rot_deg} {cx} {cy})" />'
        )
        for theta, label in items:
            lx = rx * math.cos(theta)
            ly = ry * math.sin(theta)
            px = cx + lx * math.cos(ang) - ly * math.sin(ang)
            py = cy + lx * math.sin(ang) + ly * math.cos(ang)
            bw = max(62, len(label) * 7.2 + 22)
            nodes.append(
                f'<line x1="{cx}" y1="{cy}" x2="{px:.1f}" y2="{py:.1f}" stroke="{col}" stroke-width="0.7" stroke-opacity="0.2" />'
                f'<circle cx="{px:.1f}" cy="{py:.1f}" r="9" fill="{col}" opacity="0.2" />'
                f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4.5" fill="{col}" />'
                f'<rect x="{px - bw / 2:.1f}" y="{py - 30:.1f}" width="{bw:.1f}" height="21" rx="10.5" fill="#0b101b" fill-opacity="0.92" stroke="{col}" stroke-opacity="0.75" stroke-width="1" />'
                + txt(px, py - 16, label, font_family=MONO, font_size="9.5", font_weight="700", fill="#f1f5f9", text_anchor="middle")
            )

    core = _wire_icosahedron(cx, cy, "#58d5f5")
    # Scale core down by wrapping inside transform
    core_wrapped = f'<g transform="translate({cx},{cy}) scale(0.56) translate({-cx},{-cy})">{core}</g>'

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="3D Orbital Ecosystem Constellation">
  <defs>
    <clipPath id="oClip"><rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" /></clipPath>
    <radialGradient id="oBg" cx="50%" cy="52%" r="60%">
      <stop offset="0%" stop-color="#112038" />
      <stop offset="60%" stop-color="#090e1a" />
      <stop offset="100%" stop-color="#060910" />
    </radialGradient>
    <radialGradient id="oCore" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#58d5f5" stop-opacity="0.38" />
      <stop offset="100%" stop-color="#58d5f5" stop-opacity="0" />
    </radialGradient>
  </defs>
  <g clip-path="url(#oClip)">
    <rect width="{w}" height="{h}" fill="url(#oBg)" />
    <circle cx="{cx}" cy="{cy}" r="110" fill="url(#oCore)" />
    {txt(40, 38, "ECOSYSTEM MAP  ·  3D ORBITAL CONSTELLATION", font_family=MONO, font_size="11.5", font_weight="700", fill="#58d5f5", letter_spacing="0.12em")}
    {txt(w - 40, 38, "3 RINGS  ·  9 ACTIVE SYSTEMS", font_family=MONO, font_size="10", fill="#6e7c94", text_anchor="end", letter_spacing="0.06em")}
    {"".join(rings_back)}
    {core_wrapped}
    {txt(cx, cy + 54, "RITZZ-09", font_family=MONO, font_size="10.5", font_weight="800", fill="#e6edf3", text_anchor="middle", letter_spacing="0.18em")}
    {"".join(nodes)}
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="#243044" stroke-width="1.4" />
</svg>
'''


def build_connect() -> str:
    w, h = 1000, 178
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Connect and Collaborate Call To Action">
  <defs>
    <clipPath id="ctClip"><rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" /></clipPath>
    <linearGradient id="ctBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0b1426" />
      <stop offset="50%" stop-color="#131126" />
      <stop offset="100%" stop-color="#0c1b18" />
    </linearGradient>
    <linearGradient id="ctRim" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#58d5f5" />
      <stop offset="50%" stop-color="#bc8cff" />
      <stop offset="100%" stop-color="#a6e22e" />
    </linearGradient>
  </defs>
  <g clip-path="url(#ctClip)">
    <rect width="{w}" height="{h}" fill="url(#ctBg)" />
    <rect x="44" y="34" width="236" height="24" rx="12" fill="#132218" stroke="#a6e22e" stroke-opacity="0.6" stroke-width="1" />
    <circle cx="58" cy="46" r="3.5" fill="#a6e22e" />
    {txt(70, 50, "OPEN TO COLLABORATION", font_family=MONO, font_size="9.5", font_weight="700", fill="#a6e22e", letter_spacing="0.08em")}

    {txt(44, 98, "Let's build something unforgettable.", font_size="30", font_weight="800", fill="#ffffff", letter_spacing="-0.02em")}
    {txt(44, 128, "Security engineering · CTF teams · Local-first AI · Interactive 3D web", font_size="14", fill="#9aa7bd")}
    {txt(44, 152, "linkedin.com/in/rithish-s-p   ·   sprithish1409@gmail.com   ·   github.com/Ritzz-09", font_family=MONO, font_size="11", fill="#58d5f5")}

    <!-- Right subtle 3D icosahedron emblem -->
    <g transform="translate(866,90) scale(0.76) translate(-866,-90)">{_wire_icosahedron(866, 90, "#bc8cff")}</g>
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="url(#ctRim)" stroke-width="1.5" stroke-opacity="0.65" />
</svg>
'''


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    (ASSETS / "topology-3d.svg").write_text(build_topology(), encoding="utf-8")
    (ASSETS / "stack-exploded-3d.svg").write_text(build_exploded_stack(), encoding="utf-8")
    (ASSETS / "geometry-3d.svg").write_text(build_geometry(), encoding="utf-8")
    (ASSETS / "orbit-3d.svg").write_text(build_orbit(), encoding="utf-8")
    (ASSETS / "connect-3d.svg").write_text(build_connect(), encoding="utf-8")
    print("Generated 5 expert mathematical 3D SVGs in", ASSETS)


if __name__ == "__main__":
    main()
