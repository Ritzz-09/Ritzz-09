#!/usr/bin/env python3
"""Generate cinematic 3D opening warp title, rotating 3D SecurityxDev double helix, and 3D tactical sonar radar."""

from html import escape
import math
from pathlib import Path

from build_3d_svgs import MONO, SANS, extruded_panel, panel_defs, perspective_grid, pulse_dot, txt
from build_expert_3d import _anim_line_coords, proj, rot3

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"


def build_cinema_intro() -> str:
    """Widescreen IMAX-style 3D warp starfield + rotating wireframe octahedron + gyroscope HUD."""
    w, h = 1000, 268
    cx, cy = 500, 134
    grid = perspective_grid(0, 152, 240, 1000, cols=20, rows=5, color="#58d5f5", opacity=0.14)

    # 3D wireframe octahedron rotating behind the center HUD card
    oct_v = [(1.15, 0, 0), (-1.15, 0, 0), (0, 0.95, 0), (0, -0.95, 0), (0, 0, 1.15), (0, 0, -1.15)]
    oct_e = [
        (0, 2), (0, 3), (0, 4), (0, 5),
        (1, 2), (1, 3), (1, 4), (1, 5),
        (2, 4), (4, 3), (3, 5), (5, 2),
    ]
    n_f = 18
    oct_frames = []
    for k in range(n_f + 1):
        th = 2 * math.pi * k / n_f
        oct_frames.append([proj(rot3(v, 0.35 + 0.15 * math.sin(th), th, 0.12), cx, cy, scale=86, cam_d=5.2) for v in oct_v])
    oct_lines = "".join(
        _anim_line_coords(
            [oct_frames[k][a] for k in range(n_f + 1)],
            [oct_frames[k][b] for k in range(n_f + 1)],
            "#58d5f5" if (idx % 2 == 0) else "#bc8cff", 1.2, 0.48, "12s"
        )
        for idx, (a, b) in enumerate(oct_e)
    )

    # Radial warp streaks flying outward from center vanishing point
    streaks = []
    colors = ["#58d5f5", "#a6e22e", "#bc8cff", "#ffffff", "#ff5c8a", "#f2c94c"]
    for i in range(32):
        ang = 2 * math.pi * i / 32 + 0.09
        r0 = 48 + (i % 4) * 16
        r1 = 380 + (i % 5) * 65
        x0, y0 = cx + r0 * math.cos(ang), cy + r0 * 0.42 * math.sin(ang)
        x1, y1 = cx + r1 * math.cos(ang), cy + r1 * 0.42 * math.sin(ang)
        xm, ym = cx + (r0 + 105) * math.cos(ang), cy + (r0 + 105) * 0.42 * math.sin(ang)
        col = colors[i % len(colors)]
        dur = f"{2.6 + (i % 6) * 0.45:.2f}s"
        beg = f"{(i % 7) * 0.35:.2f}s"
        streaks.append(
            f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{xm:.1f}" y2="{ym:.1f}" stroke="{col}" stroke-width="1.35" stroke-linecap="round">'
            f'<animate attributeName="x1" values="{x0:.1f};{x1:.1f}" dur="{dur}" begin="{beg}" repeatCount="indefinite" />'
            f'<animate attributeName="y1" values="{y0:.1f};{y1:.1f}" dur="{dur}" begin="{beg}" repeatCount="indefinite" />'
            f'<animate attributeName="x2" values="{xm:.1f};{x1 + 38 * math.cos(ang):.1f}" dur="{dur}" begin="{beg}" repeatCount="indefinite" />'
            f'<animate attributeName="y2" values="{ym:.1f};{y1 + 16 * math.sin(ang):.1f}" dur="{dur}" begin="{beg}" repeatCount="indefinite" />'
            f'<animate attributeName="opacity" values="0;0.85;0" dur="{dur}" begin="{beg}" repeatCount="indefinite" />'
            f'</line>'
        )

    # Corner HUD reticle brackets inside frame
    reticles = (
        '<path d="M22,52 L22,38 L36,38 M978,52 L978,38 L964,38 M22,216 L22,230 L36,230 M978,216 L978,230 L964,230" '
        'fill="none" stroke="#58d5f5" stroke-opacity="0.55" stroke-width="1.4" />'
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Cinematic 3D Opening Sequence">
  <defs>
    <clipPath id="ciClip"><rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" /></clipPath>
    <radialGradient id="ciBg" cx="50%" cy="50%" r="60%">
      <stop offset="0%" stop-color="#13223b" />
      <stop offset="55%" stop-color="#080c17" />
      <stop offset="100%" stop-color="#04060b" />
    </radialGradient>
    <linearGradient id="ciBeam" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#ff5c8a" stop-opacity="0" />
      <stop offset="28%" stop-color="#ff5c8a" stop-opacity="0.75" />
      <stop offset="50%" stop-color="#ffffff" stop-opacity="0.95" />
      <stop offset="72%" stop-color="#58d5f5" stop-opacity="0.75" />
      <stop offset="100%" stop-color="#58d5f5" stop-opacity="0" />
    </linearGradient>
    <filter id="ciGlow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="4" result="b" />
      <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
    </filter>
  </defs>

  <g clip-path="url(#ciClip)">
    <rect width="{w}" height="{h}" fill="url(#ciBg)" />
    {grid}
    {"".join(streaks)}

    <!-- Counter-tilting widescreen 3D gyroscope rings (bounded cleanly inside HUD bars) -->
    <g>
      <animateTransform attributeName="transform" type="rotate" values="-8 {cx} {cy};8 {cx} {cy};-8 {cx} {cy}" dur="12s" repeatCount="indefinite" />
      <ellipse cx="{cx}" cy="{cy}" rx="340" ry="74" fill="none" stroke="#58d5f5" stroke-width="1.2" stroke-opacity="0.42" stroke-dasharray="6 5" />
    </g>
    <g>
      <animateTransform attributeName="transform" type="rotate" values="10 {cx} {cy};-10 {cx} {cy};10 {cx} {cy}" dur="9s" repeatCount="indefinite" />
      <ellipse cx="{cx}" cy="{cy}" rx="280" ry="58" fill="none" stroke="#bc8cff" stroke-width="1.2" stroke-opacity="0.46" stroke-dasharray="3 4" />
    </g>
    <g>
      <animateTransform attributeName="transform" type="rotate" values="0 {cx} {cy};360 {cx} {cy}" dur="20s" repeatCount="indefinite" />
      <circle cx="{cx}" cy="{cy}" r="94" fill="none" stroke="#a6e22e" stroke-width="1" stroke-opacity="0.3" stroke-dasharray="4 6" />
    </g>
    {oct_lines}
    {reticles}

    <!-- Widescreen letterbox HUD edges -->
    <rect x="0" y="0" width="{w}" height="28" fill="#03050a" fill-opacity="0.94" />
    <rect x="0" y="{h - 28}" width="{w}" height="28" fill="#03050a" fill-opacity="0.94" />
    {txt(28, 17.5, "TRANSMISSION 09  //  CHENNAI, IN", font_family=MONO, font_size="9.5", fill="#6e7c94", letter_spacing="0.14em")}
    {txt(w - 28, 17.5, "REC ● 60FPS  ·  3D ENGINE", font_family=MONO, font_size="9.5", fill="#ff5c8a", text_anchor="end", letter_spacing="0.12em")}

    <!-- Center cinematic title card -->
    <line x1="100" y1="{cy}" x2="900" y2="{cy}" stroke="url(#ciBeam)" stroke-width="1.2" opacity="0.6" filter="url(#ciGlow)" />
    <rect x="256" y="76" width="488" height="116" rx="16" fill="#070b14" fill-opacity="0.88" stroke="#2a3a52" stroke-width="1.3" />
    {txt(cx, 108, "DUAL-CORE CYBER & ENGINEERING ARCHIVE", font_family=MONO, font_size="11", font_weight="700", fill="#58d5f5", text_anchor="middle", letter_spacing="0.14em")}
    {txt(cx + 2, 152, "RITZZ-09", font_size="42", font_weight="900", fill="#143248", text_anchor="middle", letter_spacing="0.18em")}
    {txt(cx, 150, "RITZZ-09", font_size="42", font_weight="900", fill="#ffffff", text_anchor="middle", letter_spacing="0.18em")}
    {txt(cx, 174, "OFFENSIVE SECURITY  ·  FULL-STACK  ·  3D WEB", font_family=MONO, font_size="10.5", fill="#a6e22e", text_anchor="middle", letter_spacing="0.11em")}

    {txt(28, h - 10, "ISACA CTF #1  ·  CYBER-X #3  ·  HACKERRANK #3", font_family=MONO, font_size="9.5", fill="#f2c94c", letter_spacing="0.1em")}
    {txt(w - 28, h - 10, "SCROLL TO EXPLORE ↓", font_family=MONO, font_size="9.5", fill="#58d5f5", text_anchor="end", letter_spacing="0.12em")}
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="#243044" stroke-width="1.4" />
</svg>
'''


def build_helix() -> str:
    """True 3D rotating Security x Developer double-helix computed across 16 smooth frames."""
    w, h = 1000, 300
    n_pairs = 18
    frames = 16
    dur = "8s"
    sec_labels = ["OWASP", "PCAP", "STRIDE", "NMAP", "SCRYPT", "BURP", "CTF", "SOCKETS", "FUZZ"]
    dev_labels = ["PYTHON", "TS", "FASTAPI", "DUCKDB", "WEBGL", "THREE.JS", "OLLAMA", "NEXT.JS", "POSTGRES"]

    # Compute 3D coords for Strand A (phase 0) and Strand B (phase pi) across 16 rotation frames
    a_frames, b_frames = [], []
    for k in range(frames + 1):
        omega = 2 * math.pi * k / frames
        ra, rb = [], []
        for i in range(n_pairs):
            x_3d = -2.45 + 4.9 * i / (n_pairs - 1)
            th = i * 0.56 - omega
            ya, za = 0.54 * math.sin(th), 0.54 * math.cos(th)
            yb, zb = 0.54 * math.sin(th + math.pi), 0.54 * math.cos(th + math.pi)
            pa = proj(rot3((x_3d, ya, za), 0.12, 0.0, 0.02), 500, 168, scale=166, cam_d=5.6)
            pb = proj(rot3((x_3d, yb, zb), 0.12, 0.0, 0.02), 500, 168, scale=166, cam_d=5.6)
            ra.append(pa)
            rb.append(pb)
        a_frames.append(ra)
        b_frames.append(rb)

    elements = []
    # Rungs connecting Strand A and Strand B
    for i in range(n_pairs):
        col = "#a6e22e" if i % 2 == 0 else "#bc8cff"
        elements.append(_anim_line_coords(
            [a_frames[k][i] for k in range(frames + 1)],
            [b_frames[k][i] for k in range(frames + 1)],
            col, 1.35, 0.48, dur
        ))

    # Backbone edges for Strand A (pink) & Strand B (cyan)
    for i in range(n_pairs - 1):
        elements.append(_anim_line_coords(
            [a_frames[k][i] for k in range(frames + 1)],
            [a_frames[k][i + 1] for k in range(frames + 1)],
            "#ff5c8a", 2.0, 0.85, dur
        ))
        elements.append(_anim_line_coords(
            [b_frames[k][i] for k in range(frames + 1)],
            [b_frames[k][i + 1] for k in range(frames + 1)],
            "#58d5f5", 2.0, 0.85, dur
        ))

    # Animated glowing base-pair spheres with depth-based radius
    for i in range(n_pairs):
        for frames_s, col in ((a_frames, "#ff5c8a"), (b_frames, "#58d5f5")):
            cxv = ";".join(f"{frames_s[k][i][0]:.1f}" for k in range(frames + 1))
            cyv = ";".join(f"{frames_s[k][i][1]:.1f}" for k in range(frames + 1))
            rv = ";".join(f"{4.0 + (frames_s[k][i][2] + 0.75) * 2.1:.1f}" for k in range(frames + 1))
            opv = ";".join(f"{max(0.35, min(1.0, 0.68 + frames_s[k][i][2] * 0.4)):.2f}" for k in range(frames + 1))
            p0 = frames_s[0][i]
            elements.append(
                f'<circle cx="{p0[0]:.1f}" cy="{p0[1]:.1f}" r="5" fill="{col}">'
                f'<animate attributeName="cx" values="{cxv}" dur="{dur}" repeatCount="indefinite" />'
                f'<animate attributeName="cy" values="{cyv}" dur="{dur}" repeatCount="indefinite" />'
                f'<animate attributeName="r" values="{rv}" dur="{dur}" repeatCount="indefinite" />'
                f'<animate attributeName="opacity" values="{opv}" dur="{dur}" repeatCount="indefinite" /></circle>'
            )

    # Top & bottom DNA label tracks
    sec_strip = "   ·   ".join(sec_labels)
    dev_strip = "   ·   ".join(dev_labels)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="3D Rotating Security x Developer Double Helix">
  <defs>
    <clipPath id="hxClip"><rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" /></clipPath>
    <linearGradient id="hxBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#100814" />
      <stop offset="50%" stop-color="#090e1a" />
      <stop offset="100%" stop-color="#07131e" />
    </linearGradient>
    <radialGradient id="hxGlow" cx="50%" cy="50%" r="55%">
      <stop offset="0%" stop-color="#bc8cff" stop-opacity="0.16" />
      <stop offset="100%" stop-color="#bc8cff" stop-opacity="0" />
    </radialGradient>
  </defs>
  <g clip-path="url(#hxClip)">
    <rect width="{w}" height="{h}" fill="url(#hxBg)" />
    <rect width="{w}" height="{h}" fill="url(#hxGlow)" />
    {txt(40, 36, "DUAL-HELIX DNA  ·  LIVE 3D ROTATING GENOME", font_family=MONO, font_size="11.5", font_weight="700", fill="#bc8cff", letter_spacing="0.12em")}
    {txt(w - 40, 36, "18 BASE PAIRS  ·  60FPS 3D", font_family=MONO, font_size="10", fill="#6e7c94", text_anchor="end", letter_spacing="0.06em")}

    {"".join(elements)}

    {txt(w / 2, 58, f"SEC STRAND:  {sec_strip}", font_family=MONO, font_size="9.5", font_weight="700", fill="#ff5c8a", text_anchor="middle", letter_spacing="0.08em")}
    {txt(w / 2, h - 18, f"DEV STRAND:  {dev_strip}", font_family=MONO, font_size="9.5", font_weight="700", fill="#58d5f5", text_anchor="middle", letter_spacing="0.08em")}
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="#243044" stroke-width="1.4" />
</svg>
'''


def build_radar() -> str:
    """3D perspective tactical sonar dome with rotating sweep wedge + live target blips + mission log."""
    w, h = 1000, 330
    rcx, rcy = 248, 178
    grid = perspective_grid(0, 120, 330, 1000, cols=16, rows=5, color="#a6e22e", opacity=0.07)

    # Tilted 3D radar rings (squashed along Y by 0.56 for 3D perspective)
    rings = []
    for rad in (44, 88, 132, 176):
        rings.append(f'<ellipse cx="{rcx}" cy="{rcy}" rx="{rad}" ry="{rad * 0.56:.1f}" fill="none" stroke="#a6e22e" stroke-width="1" stroke-opacity="0.32" />')

    # 360-deg rotating sweep wedge inside tilted 3D plane (scale(1, 0.56) around rcx, rcy!)
    sweep = f'''
    <g transform="translate({rcx},{rcy}) scale(1, 0.56)">
      <g>
        <animateTransform attributeName="transform" type="rotate" values="0;360" dur="5.5s" repeatCount="indefinite" />
        <path d="M 0,0 L 176,0 A 176,176 0 0,0 144,-101 Z" fill="url(#radSweep)" />
        <line x1="0" y1="0" x2="176" y2="0" stroke="#a6e22e" stroke-width="2" stroke-opacity="0.9" />
      </g>
    </g>'''

    blips = [
        (rcx + 92, rcy - 34, "#f2c94c", "ISACA #1", "0.4s"),
        (rcx - 108, rcy - 22, "#a6e22e", "ECHO LIVE", "2.8s"),
        (rcx + 48, rcy + 46, "#58d5f5", "FINDRA AI", "1.4s"),
        (rcx - 58, rcy + 40, "#ff5c8a", "SLYTHEXA", "3.9s"),
        (rcx + 92, rcy + 22, "#bc8cff", "CREDVAULT", "0.9s"),
    ]
    blip_svg = []
    for bx, by, col, lbl, beg in blips:
        blip_svg.append(
            f'<circle cx="{bx}" cy="{by}" r="3.5" fill="{col}">'
            f'<animate attributeName="opacity" values="0.35;1;0.35" dur="5.5s" begin="{beg}" repeatCount="indefinite" /></circle>'
            f'<circle cx="{bx}" cy="{by}" r="10" fill="none" stroke="{col}" stroke-width="1">'
            f'<animate attributeName="r" values="3;16;3" dur="5.5s" begin="{beg}" repeatCount="indefinite" />'
            f'<animate attributeName="opacity" values="0.9;0;0.9" dur="5.5s" begin="{beg}" repeatCount="indefinite" /></circle>'
            + txt(bx + 9, by + 3, lbl, font_family=MONO, font_size="8.5", font_weight="700", fill=col)
        )

    feed = [
        ("[TARGET_01]", "ISACA CTF 2026 — 1ST PLACE", "SECURE AI SUMMIT · VERIFIED", "#f2c94c", "0s"),
        ("[TARGET_02]", "CYBER-X HUNT — 3RD PRIZE", "DSCET CHENNAI · NATIONAL CTF", "#a6e22e", "0.5s"),
        ("[TARGET_03]", "ECHO PLATFORM — LIVE PROD", "VERCEL + NEON POSTGRES", "#58d5f5", "1.0s"),
        ("[TARGET_04]", "4× INTERNSHIP COMPLETIONS", "ELEVATE · EDVYRO · NW · THIRANEX", "#bc8cff", "1.5s"),
    ]
    feed_svg = []
    for i, (tag, title, sub, col, beg) in enumerate(feed):
        fy = 74 + i * 58
        feed_svg.append(extruded_panel(476, fy, 484, 46, 5, col, f"rf{i}", 10))
        feed_svg.append(pulse_dot(496, fy + 23, 3.2, col, "2.8s", beg))
        feed_svg.append(txt(510, fy + 19, tag, font_family=MONO, font_size="9", font_weight="700", fill=col))
        feed_svg.append(txt(588, fy + 19, title, font_family=MONO, font_size="11", font_weight="700", fill="#ffffff"))
        feed_svg.append(txt(510, fy + 36, sub, font_family=MONO, font_size="9.5", fill="#8b97ac"))

    defs = "".join(panel_defs(f"rf{i}", f[3]) for i, f in enumerate(feed))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="3D Tactical Sonar Dome and Live Threat Radar">
  <defs>
    <clipPath id="rdClip"><rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" /></clipPath>
    <linearGradient id="rdBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#060c0e" />
      <stop offset="50%" stop-color="#081316" />
      <stop offset="100%" stop-color="#070a12" />
    </linearGradient>
    <linearGradient id="radSweep" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#a6e22e" stop-opacity="0.02" />
      <stop offset="100%" stop-color="#a6e22e" stop-opacity="0.42" />
    </linearGradient>
    {defs}
  </defs>
  <g clip-path="url(#rdClip)">
    <rect width="{w}" height="{h}" fill="url(#rdBg)" />
    {grid}
    {txt(40, 38, "TACTICAL RADAR  ·  3D SONAR TELEMETRY", font_family=MONO, font_size="11.5", font_weight="700", fill="#a6e22e", letter_spacing="0.12em")}
    {txt(w - 40, 38, "SWEEP: 360° ACTIVE  ·  ALL NODES NOMINAL", font_family=MONO, font_size="10", fill="#6e7c94", text_anchor="end", letter_spacing="0.06em")}

    <!-- Left 3D radar dome -->
    <line x1="{rcx - 186}" y1="{rcy}" x2="{rcx + 186}" y2="{rcy}" stroke="#a6e22e" stroke-opacity="0.2" stroke-width="1" />
    <line x1="{rcx}" y1="{rcy - 106}" x2="{rcx}" y2="{rcy + 106}" stroke="#a6e22e" stroke-opacity="0.2" stroke-width="1" />
    {"".join(rings)}
    {sweep}
    {"".join(blip_svg)}
    {txt(rcx, rcy + 124, "SECTOR: SEC::OPS × DEV::BUILD", font_family=MONO, font_size="9.5", fill="#6e7c94", text_anchor="middle", letter_spacing="0.08em")}

    <!-- Right live tactical feed -->
    {"".join(feed_svg)}
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="#243044" stroke-width="1.4" />
</svg>
'''


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    (ASSETS / "cinema-intro-3d.svg").write_text(build_cinema_intro(), encoding="utf-8")
    (ASSETS / "helix-3d.svg").write_text(build_helix(), encoding="utf-8")
    (ASSETS / "radar-3d.svg").write_text(build_radar(), encoding="utf-8")
    print("Generated 3 cinematic 3D SVGs in", ASSETS)


if __name__ == "__main__":
    main()
