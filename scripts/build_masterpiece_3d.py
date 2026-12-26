#!/usr/bin/env python3
"""Generate flagship 3D mathematical Trefoil Torus-Knot + Shader Specs and Live 3D Isometric Cyber Range."""

import math
from pathlib import Path

from build_3d_svgs import MONO, extruded_panel, iso_cube, panel_defs, perspective_grid, pulse_dot, txt
from build_expert_3d import _anim_line_coords, lerp_hex, proj, rot3

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"


def build_torus_knot() -> str:
    """True 3D animated (2,3)-Torus Knot parametric shader mesh + 4x 3D Architecture cards."""
    w, h = 1000, 344
    cx, cy = 248, 174
    n_pts = 48
    frames = 18
    dur = "10s"

    # Parametric (p=2, q=3) trefoil knot + secondary parallel ribbon
    knot_frames = []
    ribbon_frames = []
    for k in range(frames + 1):
        omega = 2 * math.pi * k / frames
        kf, rf = [], []
        for i in range(n_pts):
            t = 2 * math.pi * i / n_pts
            r = 1.0 + 0.42 * math.cos(3 * t)
            x = r * math.cos(2 * t)
            y = r * math.sin(2 * t)
            z = 0.58 * math.sin(3 * t)
            p_main = proj(rot3((x, y, z), 0.52, omega, 0.22 * math.sin(omega)), cx, cy, scale=80, cam_d=5.4)
            p_rib = proj(rot3((x * 1.09, y * 1.09, z + 0.14), 0.52, omega, 0.22 * math.sin(omega)), cx, cy, scale=80, cam_d=5.4)
            kf.append(p_main)
            rf.append(p_rib)
        knot_frames.append(kf)
        ribbon_frames.append(rf)

    lines = []
    for i in range(n_pts):
        nxt = (i + 1) % n_pts
        c = lerp_hex("#ff5c8a", "#58d5f5", abs(math.sin(math.pi * i / n_pts)))
        lines.append(_anim_line_coords(
            [knot_frames[k][i] for k in range(frames + 1)],
            [knot_frames[k][nxt] for k in range(frames + 1)],
            c, 2.5, 0.92, dur
        ))
        if i % 2 == 0:
            lines.append(_anim_line_coords(
                [knot_frames[k][i] for k in range(frames + 1)],
                [ribbon_frames[k][i] for k in range(frames + 1)],
                "#a6e22e", 1.1, 0.55, dur
            ))
        lines.append(_anim_line_coords(
            [ribbon_frames[k][i] for k in range(frames + 1)],
            [ribbon_frames[k][nxt] for k in range(frames + 1)],
            "#bc8cff", 1.15, 0.58, dur
        ))

    # Orbiting glowing vertex trace pulse riding along knot_frames[k]
    pulse_x = ";".join(f"{knot_frames[k][(k * 2) % n_pts][0]:.1f}" for k in range(frames + 1))
    pulse_y = ";".join(f"{knot_frames[k][(k * 2) % n_pts][1]:.1f}" for k in range(frames + 1))

    cards = [
        ("tk0", 488, 66, 224, 114, "#58d5f5", "01 · 3D & WEBGL", "Three.js · 4D GLSL", "Real-time shaders & meshes", "FloatChat · Museum of Almost", "0s"),
        ("tk1", 732, 66, 228, 114, "#ff5c8a", "02 · OFFENSIVE SEC", "Burp · Nmap · PCAP", "Exploit dev & CTF forensics", "1st ISACA · 3rd Cyber-X", "1.4s"),
        ("tk2", 488, 198, 224, 114, "#a6e22e", "03 · GRAPH & AI", "DuckDB · Local RAG", "Ollama · Context retrieval", "ECHO · Findra · Aizen", "2.8s"),
        ("tk3", 732, 198, 228, 114, "#bc8cff", "04 · PROD SYSTEMS", "FastAPI · Next · Neon", "Shipped end-to-end cloud", "CredVault · Life-XP", "4.2s"),
    ]
    defs = "".join(panel_defs(c[0], c[5]) for c in cards)
    card_svg = []
    for cid, x, y, cw, ch, col, tag, head, sub1, sub2, beg in cards:
        card_svg.append(extruded_panel(x, y, cw, ch, 8, col, cid, 14, "6.5s", beg))
        card_svg.append(pulse_dot(x + 20, y + 24, 3.5, col, "2.8s", beg))
        card_svg.append(txt(x + 32, y + 28, tag, font_family=MONO, font_size="10", font_weight="700", fill=col, letter_spacing="0.06em"))
        card_svg.append(txt(x + 18, y + 54, head, font_size="15.5", font_weight="700", fill="#ffffff"))
        card_svg.append(txt(x + 18, y + 76, sub1, font_size="11.5", fill="#9aa7bd"))
        card_svg.append(txt(x + 18, y + 98, sub2, font_family=MONO, font_size="10", fill=col))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="3D Parametric Trefoil Torus Knot and Engineering Domains">
  <defs>
    <clipPath id="tkClip"><rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" /></clipPath>
    <linearGradient id="tkBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#070b15" />
      <stop offset="50%" stop-color="#0d1226" />
      <stop offset="100%" stop-color="#070a12" />
    </linearGradient>
    <radialGradient id="tkCore" cx="25%" cy="54%" r="36%">
      <stop offset="0%" stop-color="#58d5f5" stop-opacity="0.22" />
      <stop offset="55%" stop-color="#bc8cff" stop-opacity="0.09" />
      <stop offset="100%" stop-color="#070a12" stop-opacity="0" />
    </radialGradient>
    {defs}
  </defs>
  <g clip-path="url(#tkClip)">
    <rect width="{w}" height="{h}" fill="url(#tkBg)" />
    <rect width="{w}" height="{h}" fill="url(#tkCore)" />
    {perspective_grid(0, 140, 344, 1000, cols=16, rows=5, color="#58d5f5", opacity=0.08)}
    {txt(40, 36, "PARAMETRIC 3D KNOT  ·  (2,3) TOROIDAL MANIFOLD", font_family=MONO, font_size="11.5", font_weight="700", fill="#58d5f5", letter_spacing="0.12em")}
    {txt(w - 40, 36, "48 VERTICES  ·  DUAL-RIBBON ROTATION", font_family=MONO, font_size="10", fill="#6e7c94", text_anchor="end", letter_spacing="0.06em")}

    {"".join(lines)}
    <circle cx="{knot_frames[0][0][0]:.1f}" cy="{knot_frames[0][0][1]:.1f}" r="4.5" fill="#ffffff">
      <animate attributeName="cx" values="{pulse_x}" dur="{dur}" repeatCount="indefinite" />
      <animate attributeName="cy" values="{pulse_y}" dur="{dur}" repeatCount="indefinite" />
    </circle>
    {txt(cx, 318, "r(t) = 1 + 0.42·cos(3t) · Z-DEPTH PROJECTION", font_family=MONO, font_size="9.5", fill="#6e7c94", text_anchor="middle")}

    {"".join(card_svg)}
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="#243044" stroke-width="1.4" />
</svg>
'''


def build_cyber_range() -> str:
    """Isometric 3D Red-Team x Blue-Team Cyber Range & Full-Stack Production Pipeline."""
    w, h = 1000, 346
    grid = perspective_grid(0, 118, 346, 1000, cols=18, rows=6, color="#a6e22e", opacity=0.09)

    nodes = [
        ("cr0", 142, 150, "#ff5c8a", "01 · RECON & PROBE", "Burp · Nmap · ffuf", "OWASP Attack Sim", "TLS 1.3 · SANDBOXED", "PROBE : 443", "4.4s"),
        ("cr1", 380, 126, "#a6e22e", "02 · WAF & FORENSICS", "PCAP · Suricata · IDS", "Packet Inspection", "ZERO LEAKS VERIFIED", "SHIELD : ON", "5.0s"),
        ("cr2", 618, 150, "#58d5f5", "03 · API & 3D CORE", "FastAPI · Next · WebGL", "ECHO · FloatChat", "P99 < 18MS LIVE", "HTTP : 200", "4.6s"),
        ("cr3", 856, 126, "#bc8cff", "04 · DATA & AI VAULT", "Neon PG · DuckDB · RAG", "CredVault · Findra", "ENCRYPTED AT REST", "SYNC : OK", "5.4s"),
    ]

    # Isometric conduit paths linking towers + animated packets flowing both ways
    conduits = []
    for idx in range(len(nodes) - 1):
        x1, y1 = nodes[idx][1], nodes[idx][2] + 4
        x2, y2 = nodes[idx + 1][1], nodes[idx + 1][2] + 4
        c_col = nodes[idx + 1][3]
        conduits.append(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c_col}" stroke-width="2" stroke-opacity="0.35" stroke-dasharray="5 5" />'
            f'<circle r="4" fill="#ffffff">'
            f'<animate attributeName="cx" values="{x1};{x2}" dur="{2.2 + idx * 0.3:.1f}s" repeatCount="indefinite" />'
            f'<animate attributeName="cy" values="{y1};{y2}" dur="{2.2 + idx * 0.3:.1f}s" repeatCount="indefinite" />'
            f'</circle>'
            f'<circle r="3" fill="{c_col}">'
            f'<animate attributeName="cx" values="{x2};{x1}" dur="{2.8 + idx * 0.3:.1f}s" repeatCount="indefinite" />'
            f'<animate attributeName="cy" values="{y2};{y1}" dur="{2.8 + idx * 0.3:.1f}s" repeatCount="indefinite" />'
            f'</circle>'
        )

    defs = "".join(panel_defs(n[0], n[3]) for n in nodes)
    towers_svg = []
    for cid, nx, ny, col, title, stack, desc, badge, top_pill, float_dur in nodes:
        # Overhead HUD telemetry pill + beam + glowing dual floor rings + 3D cube tower
        towers_svg.append(
            f'<rect x="{nx - 48}" y="{ny - 62}" width="96" height="20" rx="10" fill="#0b111e" stroke="{col}" stroke-opacity="0.65" stroke-width="1" />'
            + txt(nx, ny - 49, top_pill, font_family=MONO, font_size="8.5", font_weight="700", fill=col, text_anchor="middle", letter_spacing="0.06em")
            + f'<line x1="{nx}" y1="{ny - 42}" x2="{nx}" y2="{ny - 24}" stroke="{col}" stroke-opacity="0.35" stroke-width="1" stroke-dasharray="2 3" />'
        )
        towers_svg.append(
            f'<ellipse cx="{nx}" cy="{ny + 30}" rx="48" ry="15" fill="{col}" fill-opacity="0.14" stroke="{col}" stroke-opacity="0.45" stroke-width="1">'
            f'<animate attributeName="rx" values="36;56;36" dur="4.2s" begin="{float_dur}" repeatCount="indefinite" />'
            f'<animate attributeName="stroke-opacity" values="0.65;0.12;0.65" dur="4.2s" begin="{float_dur}" repeatCount="indefinite" /></ellipse>'
        )
        towers_svg.append(f'<ellipse cx="{nx}" cy="{ny + 30}" rx="28" ry="9" fill="none" stroke="{col}" stroke-opacity="0.7" stroke-width="1.2" />')
        towers_svg.append(iso_cube(nx, ny, 24, "#1e293b", "#101726", "#0b111d", col, 0.96, float_dur, 6.0))
        # Extruded telemetry card beneath each 3D node
        cx_box = nx - 104
        cy_box = 218
        towers_svg.append(extruded_panel(cx_box, cy_box, 208, 102, 8, col, cid, 12, "7s"))
        towers_svg.append(pulse_dot(cx_box + 18, cy_box + 22, 3.2, col, "2.5s"))
        towers_svg.append(txt(cx_box + 28, cy_box + 26, title, font_family=MONO, font_size="9.5", font_weight="700", fill=col, letter_spacing="0.05em"))
        towers_svg.append(txt(cx_box + 16, cy_box + 50, stack, font_size="13.5", font_weight="700", fill="#ffffff"))
        towers_svg.append(txt(cx_box + 16, cy_box + 70, desc, font_size="11", fill="#9aa7bd"))
        towers_svg.append(txt(cx_box + 16, cy_box + 88, badge, font_family=MONO, font_size="8.5", font_weight="700", fill=col))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="3D Isometric Cyber Range and Production Architecture">
  <defs>
    <clipPath id="crClip"><rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" /></clipPath>
    <linearGradient id="crBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0d0710" />
      <stop offset="50%" stop-color="#080e1a" />
      <stop offset="100%" stop-color="#08121c" />
    </linearGradient>
    {defs}
  </defs>
  <g clip-path="url(#crClip)">
    <rect width="{w}" height="{h}" fill="url(#crBg)" />
    {grid}
    {txt(40, 36, "CYBER RANGE  ·  3D RED-TEAM × PRODUCTION TRAFFIC SIM", font_family=MONO, font_size="11.5", font_weight="700", fill="#ff5c8a", letter_spacing="0.12em")}
    {txt(w - 40, 36, "LIVE TELEMETRY  ·  ISOMETRIC MESH", font_family=MONO, font_size="10", fill="#6e7c94", text_anchor="end", letter_spacing="0.06em")}

    {"".join(conduits)}
    {"".join(towers_svg)}
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="#243044" stroke-width="1.4" />
</svg>
'''


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    outputs = {
        "torus-knot-3d.svg": build_torus_knot(),
        "cyber-range-3d.svg": build_cyber_range(),
    }
    for name, svg in outputs.items():
        (ASSETS / name).write_text(svg, encoding="utf-8")
    print(f"Generated {len(outputs)} masterpiece 3D SVGs in {ASSETS}")


if __name__ == "__main__":
    main()
