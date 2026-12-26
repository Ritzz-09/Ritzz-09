#!/usr/bin/env python3
"""Generate animated mathematically projected 3D SVG stages (spinning torus, icosahedron, 4D tesseract, orbiting constellation, breathing stack, scanning topology)."""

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
    cx, sx = math.cos(rx), math.sin(rx)
    y, z = y * cx - z * sx, y * sx + z * cx
    cy, sy = math.cos(ry), math.sin(ry)
    x, z = x * cy + z * sy, -x * sy + z * cy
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
    return f"#{int(r1 + (r2 - r1) * t):02x}{int(g1 + (g2 - g1) * t):02x}{int(b1 + (b2 - b1) * t):02x}"


def _anim_line_coords(frames_p1, frames_p2, color: str, width: float, op: float, dur: str) -> str:
    x1v = ";".join(f"{p[0]:.1f}" for p in frames_p1)
    y1v = ";".join(f"{p[1]:.1f}" for p in frames_p1)
    x2v = ";".join(f"{p[0]:.1f}" for p in frames_p2)
    y2v = ";".join(f"{p[1]:.1f}" for p in frames_p2)
    p0, q0 = frames_p1[0], frames_p2[0]
    return (
        f'<line x1="{p0[0]:.1f}" y1="{p0[1]:.1f}" x2="{q0[0]:.1f}" y2="{q0[1]:.1f}" '
        f'stroke="{color}" stroke-width="{width}" stroke-opacity="{op:.2f}">'
        f'<animate attributeName="x1" values="{x1v}" dur="{dur}" repeatCount="indefinite" />'
        f'<animate attributeName="y1" values="{y1v}" dur="{dur}" repeatCount="indefinite" />'
        f'<animate attributeName="x2" values="{x2v}" dur="{dur}" repeatCount="indefinite" />'
        f'<animate attributeName="y2" values="{y2v}" dur="{dur}" repeatCount="indefinite" />'
        f'</line>'
    )


def _wire_torus_anim(cx: float, cy: float, color: str, frames: int = 12) -> str:
    R, r = 0.85, 0.34
    nu, nv = 16, 8
    raw = []
    for i in range(nu):
        u = 2 * math.pi * i / nu
        row = []
        for j in range(nv):
            v = 2 * math.pi * j / nv
            row.append(((R + r * math.cos(v)) * math.cos(u), (R + r * math.cos(v)) * math.sin(u), r * math.sin(v)))
        raw.append(row)

    # Precompute projected frames for full 360-deg smooth spin
    proj_frames = []
    for k in range(frames + 1):
        ang = 2 * math.pi * k / frames
        rx = 0.65 + 0.18 * math.sin(ang)
        ry = 0.45 + ang
        rz = 0.15
        pf = [[proj(rot3(raw[i][j], rx, ry, rz), cx, cy, scale=64, cam_d=4.2) for j in range(nv)] for i in range(nu)]
        proj_frames.append(pf)

    out = []
    for i in range(nu):
        for j in range(nv):
            ni, nj = (i + 1) % nu, (j + 1) % nv
            f_a = [proj_frames[k][i][j] for k in range(frames + 1)]
            f_b = [proj_frames[k][ni][j] for k in range(frames + 1)]
            f_c = [proj_frames[k][i][nj] for k in range(frames + 1)]
            out.append(_anim_line_coords(f_a, f_b, color, 0.9, 0.68, "10s"))
            out.append(_anim_line_coords(f_a, f_c, color, 0.85, 0.55, "10s"))
    return "".join(out)


def _wire_icosahedron_anim(cx: float, cy: float, color: str, frames: int = 12, dur: str = "8s", scale: float = 76.0) -> str:
    phi = (1 + math.sqrt(5)) / 2
    raw_v = [
        (-1, phi, 0), (1, phi, 0), (-1, -phi, 0), (1, -phi, 0),
        (0, -1, phi), (0, 1, phi), (0, -1, -phi), (0, 1, -phi),
        (phi, 0, -1), (phi, 0, 1), (-phi, 0, -1), (-phi, 0, 1),
    ]
    norm_v = [tuple(c / math.sqrt(sum(q * q for q in p)) for c in p) for p in raw_v]
    edges_idx = [
        (i, j) for i in range(12) for j in range(i + 1, 12)
        if abs(sum((raw_v[i][k] - raw_v[j][k]) ** 2 for k in range(3)) - 4.0) < 0.05
    ]

    v_frames = []
    for k in range(frames + 1):
        ang = 2 * math.pi * k / frames
        v_frames.append([proj(rot3(p, 0.45 + 0.15 * math.sin(ang), 0.85 + ang, 0.2), cx, cy, scale=scale, cam_d=4.0) for p in norm_v])

    out = []
    for i, j in edges_idx:
        out.append(_anim_line_coords([v_frames[k][i] for k in range(frames + 1)], [v_frames[k][j] for k in range(frames + 1)], color, 1.25, 0.72, dur))

    for i in range(12):
        cxv = ";".join(f"{v_frames[k][i][0]:.1f}" for k in range(frames + 1))
        cyv = ";".join(f"{v_frames[k][i][1]:.1f}" for k in range(frames + 1))
        p0 = v_frames[0][i]
        out.append(
            f'<circle cx="{p0[0]:.1f}" cy="{p0[1]:.1f}" r="2.8" fill="{color}" opacity="0.9">'
            f'<animate attributeName="cx" values="{cxv}" dur="{dur}" repeatCount="indefinite" />'
            f'<animate attributeName="cy" values="{cyv}" dur="{dur}" repeatCount="indefinite" />'
            f'</circle>'
        )
    return "".join(out)


def _wire_tesseract_anim(cx: float, cy: float, color: str, frames: int = 12) -> str:
    raw4 = [(x, y, z, w4) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1) for w4 in (-1, 1)]
    edges_idx = [(i, j) for i in range(16) for j in range(i + 1, 16) if sum(raw4[i][k] != raw4[j][k] for k in range(4)) == 1]

    v_frames = []
    for k in range(frames + 1):
        ang = 2 * math.pi * k / frames
        pts = []
        for x, y, z, w4 in raw4:
            # True 4D rotation in XW & ZW planes
            c1, s1 = math.cos(0.55 + ang), math.sin(0.55 + ang)
            x, w4 = x * c1 - w4 * s1, x * s1 + w4 * c1
            c2, s2 = math.cos(0.35 + ang * 0.5), math.sin(0.35 + ang * 0.5)
            z, w4 = z * c2 - w4 * s2, z * s2 + w4 * c2
            f4 = 2.6 / (2.6 - w4 * 0.55)
            p3 = (x * f4 * 0.62, y * f4 * 0.62, z * f4 * 0.62)
            pts.append(proj(rot3(p3, 0.42, 0.58 + ang * 0.5, 0.08), cx, cy - 10, scale=58, cam_d=4.4))
        v_frames.append(pts)

    out = []
    for i, j in edges_idx:
        out.append(_anim_line_coords([v_frames[k][i] for k in range(frames + 1)], [v_frames[k][j] for k in range(frames + 1)], color, 1.15, 0.72, "9s"))
    for i in range(16):
        cxv = ";".join(f"{v_frames[k][i][0]:.1f}" for k in range(frames + 1))
        cyv = ";".join(f"{v_frames[k][i][1]:.1f}" for k in range(frames + 1))
        p0 = v_frames[0][i]
        out.append(
            f'<circle cx="{p0[0]:.1f}" cy="{p0[1]:.1f}" r="2.2" fill="{color}" opacity="0.88">'
            f'<animate attributeName="cx" values="{cxv}" dur="9s" repeatCount="indefinite" />'
            f'<animate attributeName="cy" values="{cyv}" dur="9s" repeatCount="indefinite" />'
            f'</circle>'
        )
    return "".join(out)


def build_geometry() -> str:
    w, h = 1000, 316
    boxes = [
        (40, "#58d5f5", "TORUS MESH", "u,v ∈ [0,2π] · 360° 3D SPIN", _wire_torus_anim),
        (354, "#a6e22e", "ICOSAHEDRON CORE", "φ = (1+√5)/2 · LIVE 3D ORBIT", _wire_icosahedron_anim),
        (668, "#bc8cff", "4D TESSERACT", "ℝ⁴ → ℝ³ → ℝ² · XW ROTATION", _wire_tesseract_anim),
    ]
    parts = []
    for x, acc, label, eq, fn in boxes:
        parts.append(f'<rect x="{x}" y="62" width="292" height="214" rx="14" fill="#0b111e" stroke="{acc}" stroke-opacity="0.42" stroke-width="1.2" />')
        parts.append(f'<circle cx="{x + 146}" cy="156" r="68" fill="{acc}" opacity="0.06" />')
        parts.append(fn(x + 146, 152, acc))
        parts.append(txt(x + 146, 246, label, font_family=MONO, font_size="11", font_weight="700", fill=acc, text_anchor="middle", letter_spacing="0.1em"))
        parts.append(txt(x + 146, 263, eq, font_family=MONO, font_size="9.5", fill="#7d8ba3", text_anchor="middle"))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Animated 3D Polyhedra and 4D Hypercube">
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
    {txt(40, 38, "COMPUTATIONAL 3D  ·  REAL-TIME 60FPS SVG PROJECTION", font_family=MONO, font_size="11.5", font_weight="700", fill="#f2c94c", letter_spacing="0.12em")}
    {txt(w - 40, 38, "SMIL KEYFRAME MATRICES  ·  ZERO JS", font_family=MONO, font_size="10", fill="#6e7c94", text_anchor="end", letter_spacing="0.06em")}
    {"".join(parts)}
    {txt(40, h - 18, "LIVE_ROTATION: ACTIVE  |  PAINTER_DEPTH  |  4D→3D→2D", font_family=MONO, font_size="9.5", fill="#556278")}
    {txt(w - 40, h - 18, "60 FPS SMIL INTERPOLATION", font_family=MONO, font_size="9.5", fill="#a6e22e", text_anchor="end")}
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="#243044" stroke-width="1.4" />
</svg>
'''


def build_topology() -> str:
    """True 3D rippling Gaussian heightmap shader mesh with animated polygon vertices."""
    w, h = 1000, 390
    nx, ny = 16, 10
    frames = 8
    dur = "7s"
    peaks = [
        (-1.15, 0.35, 1.35, 0.44, "WEB SEC", "#ff5c8a", "OWASP · Burp · ffuf", "3.6s"),
        (-0.22, -0.35, 1.12, 0.46, "FORENSICS", "#f2c94c", "PCAP · Wireshark · OSINT", "4.2s"),
        (0.55, 0.38, 1.28, 0.46, "LOCAL AI", "#58d5f5", "Ollama · RAG · OCR", "3.9s"),
        (1.25, -0.25, 1.05, 0.42, "3D & WEB", "#a6e22e", "Three.js · 4D WebGL · TS", "4.5s"),
    ]

    def height(x: float, y: float, phase: float = 0.0) -> float:
        z = 0.09 * math.sin(x * 2.4 + phase) * math.cos(y * 2.2 - phase * 0.5)
        for px, py, amp, sig, *_ in peaks:
            z += amp * math.exp(-((x - px) ** 2 + (y - py) ** 2) / (2 * sig * sig))
        return z

    rx, ry, rz = -0.92, 0.0, 0.30
    xs = [-2.0 + 4.0 * i / nx for i in range(nx + 1)]
    ys = [-1.2 + 2.4 * j / ny for j in range(ny + 1)]

    frame_grids = []
    for k in range(frames + 1):
        phase = 2 * math.pi * k / frames
        frame_grids.append([
            [(proj(rot3((x, y, height(x, y, phase) * 0.85 - 0.15), rx, ry, rz), 500, 266, scale=168, cam_d=5.8), height(x, y, phase)) for x in xs]
            for y in ys
        ])

    quads = []
    for j in range(ny):
        for i in range(nx):
            p00, z00 = frame_grids[0][j][i]
            p10, z10 = frame_grids[0][j][i + 1]
            p11, z11 = frame_grids[0][j + 1][i + 1]
            p01, z01 = frame_grids[0][j + 1][i]
            depth = (p00[2] + p10[2] + p11[2] + p01[2]) / 4
            az = (z00 + z10 + z11 + z01) / 4
            pts_frames = []
            for k in range(frames + 1):
                q00 = frame_grids[k][j][i][0]
                q10 = frame_grids[k][j][i + 1][0]
                q11 = frame_grids[k][j + 1][i + 1][0]
                q01 = frame_grids[k][j + 1][i][0]
                pts_frames.append(f"{q00[0]:.1f},{q00[1]:.1f} {q10[0]:.1f},{q10[1]:.1f} {q11[0]:.1f},{q11[1]:.1f} {q01[0]:.1f},{q01[1]:.1f}")
            quads.append((depth, az, pts_frames))

    quads.sort(key=lambda q: q[0])
    polys = []
    for _, az, pts_frames in quads:
        t = max(0.0, min(1.0, (az + 0.05) / 1.35))
        if t < 0.35:
            fill, stroke = lerp_hex("#0a101f", "#122a44", t / 0.35), lerp_hex("#1c2b45", "#2c6b94", t / 0.35)
        elif t < 0.7:
            fill, stroke = lerp_hex("#122a44", "#1b4b66", (t - 0.35) / 0.35), lerp_hex("#2c6b94", "#58d5f5", (t - 0.35) / 0.35)
        else:
            fill, stroke = lerp_hex("#1b4b66", "#2c5f48", (t - 0.7) / 0.3), lerp_hex("#58d5f5", "#a6e22e", (t - 0.7) / 0.3)
        vals = ";".join(pts_frames)
        polys.append(
            f'<polygon points="{pts_frames[0]}" fill="{fill}" fill-opacity="0.88" stroke="{stroke}" stroke-width="0.75" stroke-opacity="0.84">'
            f'<animate attributeName="points" values="{vals}" dur="{dur}" repeatCount="indefinite" /></polygon>'
        )

    beacons = []
    for idx, (px, py, amp, _, label, color, sub, pdur) in enumerate(peaks):
        pz = height(px, py, 0.0)
        sx, sy, _ = proj(rot3((px, py, pz * 0.85 - 0.15), rx, ry, rz), 500, 266, scale=168, cam_d=5.8)
        top_y = max(72, sy - (58 if idx % 2 == 0 else 78))
        beacons.append(
            f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{sx:.1f}" y2="{top_y + 18:.1f}" stroke="{color}" stroke-width="1.2" stroke-dasharray="3 3" opacity="0.85" />'
            f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="4.5" fill="{color}" />'
            f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="9" fill="{color}" opacity="0.25">'
            f'<animate attributeName="r" values="5;16;5" dur="{pdur}" repeatCount="indefinite" />'
            f'<animate attributeName="opacity" values="0.5;0.05;0.5" dur="{pdur}" repeatCount="indefinite" /></circle>'
            f'<g><animateTransform attributeName="transform" type="translate" values="0,0;0,-4;0,0" dur="{pdur}" repeatCount="indefinite" />'
            f'<rect x="{sx - 68:.1f}" y="{top_y - 18:.1f}" width="136" height="36" rx="9" fill="#0b101b" fill-opacity="0.94" stroke="{color}" stroke-opacity="0.78" stroke-width="1.1" />'
            + txt(sx, top_y - 3, label, font_family=MONO, font_size="10.5", font_weight="700", fill=color, text_anchor="middle", letter_spacing="0.08em")
            + txt(sx, top_y + 11, sub, font_size="9.5", fill="#9aa7bd", text_anchor="middle")
            + '</g>'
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
      <stop offset="0%" stop-color="#58d5f5" stop-opacity="0.18" />
      <stop offset="100%" stop-color="#58d5f5" stop-opacity="0" />
    </radialGradient>
    <linearGradient id="tScan" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#58d5f5" stop-opacity="0" />
      <stop offset="50%" stop-color="#58d5f5" stop-opacity="0.22" />
      <stop offset="100%" stop-color="#58d5f5" stop-opacity="0" />
    </linearGradient>
  </defs>
  <g clip-path="url(#tClip)">
    <rect width="{w}" height="{h}" fill="url(#tBg)" />
    <rect width="{w}" height="{h}" fill="url(#tHalo)" />
    {txt(40, 38, "3D SKILL TOPOLOGY  ·  LIVE WAVE HEIGHTMAP MESH", font_family=MONO, font_size="11.5", font_weight="700", fill="#58d5f5", letter_spacing="0.12em")}
    {txt(w - 40, 38, "PAINTER SORTED  ·  160 DYNAMIC POLYGONS  ·  Z = ΣA·exp(-r²/2σ²)", font_family=MONO, font_size="10", fill="#6e7c94", text_anchor="end", letter_spacing="0.04em")}
    {"".join(polys)}
    <rect x="-120" y="60" width="120" height="{h - 90}" fill="url(#tScan)">
      <animate attributeName="x" values="-120;1000;-120" dur="9s" repeatCount="indefinite" />
    </rect>
    {"".join(beacons)}
    {txt(40, h - 18, "CAM [rx=-52.7° rz=17.2°]  FOV 48°", font_family=MONO, font_size="9.5", fill="#556278")}
    {txt(w - 40, h - 18, "LIVE WAVE SHADER + LIDAR", font_family=MONO, font_size="9.5", fill="#58d5f5", text_anchor="end")}
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="#243044" stroke-width="1.4" />
</svg>
'''


def build_exploded_stack() -> str:
    w, h = 1000, 412
    cx = 340
    layers = [
        (308, "#ff5c8a", "L1 · KERNEL & NETSEC", "Python Sockets · Raw PCAP · Burp · Nmap · Kali · C/C++", "LOW-LEVEL & OFFENSIVE OPS", "0s"),
        (242, "#f2c94c", "L2 · DATA & EVIDENCE", "DuckDB Columnar · Neon Postgres · SQLite · Evidence Graphs", "PERSISTENCE & FORENSICS", "0.7s"),
        (176, "#58d5f5", "L3 · API & AI ENGINE", "FastAPI · Flask · Ollama (WhiteRabbit Neo) · Groq LPU · OCR", "INFERENCE & BACKEND", "1.4s"),
        (110, "#a6e22e", "L4 · UI & 3D WEBGL", "React 18 · Next.js · Three.js · 4D WebGL · Tailwind CSS", "EXPERIENCE & INTERFACES", "2.1s"),
    ]
    dw, dh, thick = 195, 58, 12

    parts = []
    # Vertical laser guide rods + ascending data pulses
    for k, (dx, dy) in enumerate([(-dw + 28, 0), (dw - 28, 0), (0, -dh + 12), (0, dh - 12)]):
        px = cx + dx
        y_bot = layers[0][0] + dy
        y_top = layers[-1][0] + dy
        parts.append(
            f'<line x1="{px:.1f}" y1="{y_bot:.1f}" x2="{px:.1f}" y2="{y_top:.1f}" '
            f'stroke="#58d5f5" stroke-width="0.9" stroke-opacity="0.28" stroke-dasharray="4 4" />'
        )
        parts.append(
            f'<circle cx="{px:.1f}" cy="{y_bot:.1f}" r="2.8" fill="#58d5f5" opacity="0.9">'
            f'<animate attributeName="cy" values="{y_bot:.1f};{y_top:.1f};{y_bot:.1f}" dur="4.2s" begin="{k * 0.6:.1f}s" repeatCount="indefinite" />'
            f'<animate attributeName="opacity" values="0;1;0" dur="4.2s" begin="{k * 0.6:.1f}s" repeatCount="indefinite" /></circle>'
        )

    for i, (ly, acc, title, stack, role, beg) in enumerate(layers):
        top = f"{cx},{ly - dh} {cx + dw},{ly} {cx},{ly + dh} {cx - dw},{ly}"
        left = f"{cx - dw},{ly} {cx},{ly + dh} {cx},{ly + dh + thick} {cx - dw},{ly + thick}"
        right = f"{cx + dw},{ly} {cx},{ly + dh} {cx},{ly + dh + thick} {cx + dw},{ly + thick}"
        parts.append(f'<g><animateTransform attributeName="transform" type="translate" values="0,0;0,-4;0,0" dur="4.6s" begin="{beg}" repeatCount="indefinite" />')
        parts.append(f'<polygon points="{left}" fill="{acc}" fill-opacity="0.16" stroke="{acc}" stroke-opacity="0.55" stroke-width="0.9" />')
        parts.append(f'<polygon points="{right}" fill="{acc}" fill-opacity="0.09" stroke="{acc}" stroke-opacity="0.45" stroke-width="0.9" />')
        parts.append(f'<polygon points="{top}" fill="#0c1322" fill-opacity="0.82" stroke="{acc}" stroke-width="1.4" stroke-opacity="0.9" />')
        parts.append(f'<line x1="{cx - dw * 0.5:.1f}" y1="{ly - dh * 0.5:.1f}" x2="{cx + dw * 0.5:.1f}" y2="{ly + dh * 0.5:.1f}" stroke="{acc}" stroke-opacity="0.2" stroke-width="0.8" />')
        parts.append(f'<line x1="{cx + dw * 0.5:.1f}" y1="{ly - dh * 0.5:.1f}" x2="{cx - dw * 0.5:.1f}" y2="{ly + dh * 0.5:.1f}" stroke="{acc}" stroke-opacity="0.2" stroke-width="0.8" />')
        parts.append(txt(cx, ly + 4, f"LAYER 0{i + 1}", font_family=MONO, font_size="10.5", font_weight="700", fill=acc, text_anchor="middle", letter_spacing="0.1em"))
        parts.append('</g>')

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
      <stop offset="0%" stop-color="#58d5f5" stop-opacity="0.16" />
      <stop offset="100%" stop-color="#58d5f5" stop-opacity="0" />
    </radialGradient>
  </defs>
  <g clip-path="url(#exClip)">
    <rect width="{w}" height="{h}" fill="url(#exBg)" />
    <rect width="{w}" height="{h}" fill="url(#exGlow)" />
    {txt(40, 38, "SYSTEMS ARCHITECTURE  ·  EXPLODED ISOMETRIC STACK", font_family=MONO, font_size="11.5", font_weight="700", fill="#a6e22e", letter_spacing="0.12em")}
    {txt(w - 40, 38, "4 LEVITATING PLANES  ·  LIVE BUS", font_family=MONO, font_size="10", fill="#6e7c94", text_anchor="end", letter_spacing="0.06em")}
    {"".join(parts)}
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="#243044" stroke-width="1.4" />
</svg>
'''


def build_orbit() -> str:
    """True orbiting 3D constellation: all 9 systems + labels + tethers revolve continuously around the icosahedron core."""
    w, h = 1000, 376
    cx, cy = 500, 198
    frames = 24
    orbits = [
        (175, 58, -14, "#a6e22e", "14s", [(0.15, "ECHO"), (3.30, "Findra")]),
        (280, 92, 11, "#58d5f5", "22s", [(0.85, "FloatChat"), (2.94, "Slythexa"), (5.03, "CredVault")]),
        (392, 124, -6, "#bc8cff", "32s", [(0.12, "Museum of Almost"), (1.69, "Aizen"), (3.26, "Life-XP"), (4.83, "Codi Craft")]),
    ]
    rings = []
    nodes = []
    for rx, ry, rot_deg, col, dur, items in orbits:
        ang = math.radians(rot_deg)
        ca, sa = math.cos(ang), math.sin(ang)
        rings.append(
            f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{col}" stroke-width="1.15" '
            f'stroke-opacity="0.34" stroke-dasharray="4 5" transform="rotate({rot_deg} {cx} {cy})" />'
        )

        for theta0, label in items:
            pts = []
            ops = []
            for k in range(frames + 1):
                th = theta0 + 2 * math.pi * k / frames
                lx = rx * math.cos(th)
                ly = ry * math.sin(th)
                px = cx + lx * ca - ly * sa
                py = cy + lx * sa + ly * ca
                pts.append((px, py))
                ops.append(0.55 + 0.45 * (0.5 + 0.5 * math.sin(th)))

            x0, y0 = pts[0]
            bw = max(64, len(label) * 7.2 + 22)
            x_vals = ";".join(f"{px:.1f}" for px, _ in pts)
            y_vals = ";".join(f"{py:.1f}" for _, py in pts)
            rect_x_vals = ";".join(f"{px - bw / 2:.1f}" for px, _ in pts)
            rect_y_vals = ";".join(f"{py - 30:.1f}" for _, py in pts)
            txt_y_vals = ";".join(f"{py - 16:.1f}" for _, py in pts)
            op_vals = ";".join(f"{op:.2f}" for op in ops)
            halo_op_vals = ";".join(f"{op * 0.25:.2f}" for op in ops)

            # Tether line tracking orbiting planet
            nodes.append(
                f'<line x1="{cx}" y1="{cy}" x2="{x0:.1f}" y2="{y0:.1f}" stroke="{col}" stroke-width="0.85" stroke-opacity="0.26">'
                f'<animate attributeName="x2" values="{x_vals}" dur="{dur}" repeatCount="indefinite" />'
                f'<animate attributeName="y2" values="{y_vals}" dur="{dur}" repeatCount="indefinite" /></line>'
            )
            # Orbiting halo, core dot, pill rect, and upright label using pure scalar SMIL
            nodes.append(
                f'<circle cx="{x0:.1f}" cy="{y0:.1f}" r="9.5" fill="{col}" opacity="0.24">'
                f'<animate attributeName="cx" values="{x_vals}" dur="{dur}" repeatCount="indefinite" />'
                f'<animate attributeName="cy" values="{y_vals}" dur="{dur}" repeatCount="indefinite" />'
                f'<animate attributeName="opacity" values="{halo_op_vals}" dur="{dur}" repeatCount="indefinite" /></circle>'
                f'<circle cx="{x0:.1f}" cy="{y0:.1f}" r="4.6" fill="{col}" opacity="{ops[0]:.2f}">'
                f'<animate attributeName="cx" values="{x_vals}" dur="{dur}" repeatCount="indefinite" />'
                f'<animate attributeName="cy" values="{y_vals}" dur="{dur}" repeatCount="indefinite" />'
                f'<animate attributeName="opacity" values="{op_vals}" dur="{dur}" repeatCount="indefinite" /></circle>'
                f'<rect x="{x0 - bw / 2:.1f}" y="{y0 - 30:.1f}" width="{bw:.1f}" height="21" rx="10.5" fill="#0b101b" fill-opacity="0.94" stroke="{col}" stroke-opacity="0.85" stroke-width="1" opacity="{ops[0]:.2f}">'
                f'<animate attributeName="x" values="{rect_x_vals}" dur="{dur}" repeatCount="indefinite" />'
                f'<animate attributeName="y" values="{rect_y_vals}" dur="{dur}" repeatCount="indefinite" />'
                f'<animate attributeName="opacity" values="{op_vals}" dur="{dur}" repeatCount="indefinite" /></rect>'
                f'<text x="{x0:.1f}" y="{y0 - 16:.1f}" font-family="{MONO}" font-size="9.5" font-weight="700" fill="#f1f5f9" text-anchor="middle" opacity="{ops[0]:.2f}">{escape(label)}'
                f'<animate attributeName="x" values="{x_vals}" dur="{dur}" repeatCount="indefinite" />'
                f'<animate attributeName="y" values="{txt_y_vals}" dur="{dur}" repeatCount="indefinite" />'
                f'<animate attributeName="opacity" values="{op_vals}" dur="{dur}" repeatCount="indefinite" /></text>'
            )

    core = _wire_icosahedron_anim(cx, cy, "#58d5f5", frames=12, dur="7s", scale=44.0)
    ping_ripples = "".join(
        f'<ellipse cx="{cx}" cy="{cy}" rx="48" ry="18" fill="none" stroke="#58d5f5" stroke-width="1">'
        f'<animate attributeName="rx" values="48;410;48" dur="8s" begin="{b}" repeatCount="indefinite" />'
        f'<animate attributeName="ry" values="16;130;16" dur="8s" begin="{b}" repeatCount="indefinite" />'
        f'<animate attributeName="opacity" values="0.5;0;0" dur="8s" begin="{b}" repeatCount="indefinite" /></ellipse>'
        for b in ("0s", "4s")
    )
    space_stars = "".join(
        f'<circle cx="{sx}" cy="{sy}" r="{sr}" fill="#e6edf3">'
        f'<animate attributeName="opacity" values="0.15;0.85;0.15" dur="{sd}" repeatCount="indefinite" /></circle>'
        for sx, sy, sr, sd in [
            (78, 74, 1.1, "3.2s"), (164, 310, 1.2, "4.1s"), (890, 82, 1.1, "2.8s"),
            (922, 294, 1.3, "3.6s"), (286, 56, 1.0, "4.4s"), (742, 330, 1.2, "3.0s"),
        ]
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="3D Orbital Ecosystem Constellation">
  <defs>
    <clipPath id="oClip"><rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" /></clipPath>
    <radialGradient id="oBg" cx="50%" cy="52%" r="60%">
      <stop offset="0%" stop-color="#112038" />
      <stop offset="60%" stop-color="#090e1a" />
      <stop offset="100%" stop-color="#060910" />
    </radialGradient>
    <radialGradient id="oCore" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#58d5f5" stop-opacity="0.42" />
      <stop offset="100%" stop-color="#58d5f5" stop-opacity="0" />
    </radialGradient>
  </defs>
  <g clip-path="url(#oClip)">
    <rect width="{w}" height="{h}" fill="url(#oBg)" />
    <circle cx="{cx}" cy="{cy}" r="110" fill="url(#oCore)">
      <animate attributeName="r" values="98;124;98" dur="5s" repeatCount="indefinite" />
    </circle>
    {space_stars}
    {ping_ripples}
    {txt(40, 38, "ECOSYSTEM MAP  ·  LIVE 3D ORBITAL CONSTELLATION", font_family=MONO, font_size="11.5", font_weight="700", fill="#58d5f5", letter_spacing="0.12em")}
    {txt(w - 40, 38, "3 ORBITS  ·  9 REVOLVING SYSTEMS", font_family=MONO, font_size="10", fill="#6e7c94", text_anchor="end", letter_spacing="0.06em")}
    {"".join(rings)}
    {core}
    {txt(cx, cy + 54, "RITZZ-09", font_family=MONO, font_size="10.5", font_weight="800", fill="#e6edf3", text_anchor="middle", letter_spacing="0.18em")}
    {"".join(nodes)}
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="#243044" stroke-width="1.4" />
</svg>
'''


def build_connect() -> str:
    w, h = 1000, 178
    emblem = _wire_icosahedron_anim(866, 90, "#bc8cff", frames=12, dur="8s", scale=58.0)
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
    <circle cx="58" cy="46" r="7" fill="#a6e22e" opacity="0.25">
      <animate attributeName="r" values="4;10;4" dur="2.2s" repeatCount="indefinite" />
      <animate attributeName="opacity" values="0.55;0.05;0.55" dur="2.2s" repeatCount="indefinite" />
    </circle>
    <circle cx="58" cy="46" r="3.5" fill="#a6e22e" />
    {txt(70, 50, "OPEN TO COLLABORATION", font_family=MONO, font_size="9.5", font_weight="700", fill="#a6e22e", letter_spacing="0.08em")}

    {txt(44, 98, "Let's build something unforgettable.", font_size="30", font_weight="800", fill="#ffffff", letter_spacing="-0.02em")}
    {txt(44, 128, "Security engineering · CTF teams · Local-first AI · Interactive 3D web", font_size="14", fill="#9aa7bd")}
    {txt(44, 152, "linkedin.com/in/rithish-s-p   ·   sprithish1409@gmail.com   ·   github.com/Ritzz-09", font_family=MONO, font_size="11", fill="#58d5f5")}

    {emblem}
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="url(#ctRim)" stroke-width="1.5" stroke-opacity="0.7" />
</svg>
'''


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    (ASSETS / "topology-3d.svg").write_text(build_topology(), encoding="utf-8")
    (ASSETS / "stack-exploded-3d.svg").write_text(build_exploded_stack(), encoding="utf-8")
    (ASSETS / "geometry-3d.svg").write_text(build_geometry(), encoding="utf-8")
    (ASSETS / "orbit-3d.svg").write_text(build_orbit(), encoding="utf-8")
    (ASSETS / "connect-3d.svg").write_text(build_connect(), encoding="utf-8")
    print("Generated 5 animated mathematical 3D SVGs in", ASSETS)


if __name__ == "__main__":
    main()
