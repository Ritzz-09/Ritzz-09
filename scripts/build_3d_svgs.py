#!/usr/bin/env python3
"""Generate cohesive, animated 3D glassmorphic/isometric SVG stages for Ritzz-09/Ritzz-09."""

from html import escape
import re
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


def perspective_grid(
    x0: float, y_horizon: float, y_bottom: float, w: float,
    cols: int = 16, rows: int = 6, color: str = "#58d5f5", opacity: float = 0.16
) -> str:
    cx = x0 + w / 2
    lines = []
    vp_y = y_horizon - 70
    for i in range(cols + 1):
        bx = x0 + (w * i) / cols
        t_h = (y_horizon - vp_y) / (y_bottom - vp_y)
        hx = cx + (bx - cx) * t_h
        lines.append(
            f'<line x1="{hx:.1f}" y1="{y_horizon:.1f}" x2="{bx:.1f}" y2="{y_bottom:.1f}" '
            f'stroke="{color}" stroke-width="0.8" stroke-opacity="{opacity:.2f}" />'
        )
    for j in range(rows + 1):
        frac = (j / rows) ** 1.75
        y = y_horizon + (y_bottom - y_horizon) * frac
        op = opacity * (0.25 + 0.85 * frac)
        lines.append(
            f'<line x1="{x0:.1f}" y1="{y:.1f}" x2="{x0 + w:.1f}" y2="{y:.1f}" '
            f'stroke="{color}" stroke-width="0.8" stroke-opacity="{op:.2f}" />'
        )
    return "".join(lines)


def iso_cube(
    cx: float, cy: float, s: float, top_c: str, left_c: str, right_c: str,
    stroke: str = "#58d5f5", op: float = 0.9, float_dur: str = "", float_amp: float = 5.0
) -> str:
    dx = s * 0.866
    dy = s * 0.5
    top = f"{cx:.1f},{cy - s:.1f} {cx + dx:.1f},{cy - dy:.1f} {cx:.1f},{cy:.1f} {cx - dx:.1f},{cy - dy:.1f}"
    left = f"{cx - dx:.1f},{cy - dy:.1f} {cx:.1f},{cy:.1f} {cx:.1f},{cy + s:.1f} {cx - dx:.1f},{cy + dy:.1f}"
    right = f"{cx + dx:.1f},{cy - dy:.1f} {cx:.1f},{cy:.1f} {cx:.1f},{cy + s:.1f} {cx + dx:.1f},{cy + dy:.1f}"
    anim = ""
    if float_dur:
        anim = (
            f'<animateTransform attributeName="transform" type="translate" '
            f'values="0,0;0,{-float_amp:.1f};0,0" dur="{float_dur}" repeatCount="indefinite" />'
        )
    return (
        f'<g opacity="{op}">{anim}'
        f'<polygon points="{left}" fill="{left_c}" stroke="{stroke}" stroke-width="0.8" stroke-opacity="0.55" />'
        f'<polygon points="{right}" fill="{right_c}" stroke="{stroke}" stroke-width="0.8" stroke-opacity="0.55" />'
        f'<polygon points="{top}" fill="{top_c}" stroke="{stroke}" stroke-width="1" stroke-opacity="0.85" />'
        f'</g>'
    )


def sheen_sweep(x: float, y: float, w: float, h: float, rx: float, gid: str, dur: str = "6.5s", begin: str = "0s") -> str:
    """Living glass light sheen sweep + electric border pulse clipped to card bounds."""
    return f"""
  <linearGradient id="sg-{gid}" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0%" stop-color="#ffffff" stop-opacity="0" />
    <stop offset="50%" stop-color="#ffffff" stop-opacity="0.13" />
    <stop offset="100%" stop-color="#ffffff" stop-opacity="0" />
  </linearGradient>
  <clipPath id="sc-{gid}"><rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" rx="{rx}" /></clipPath>
  <g clip-path="url(#sc-{gid})">
    <rect x="{x - 140:.1f}" y="{y:.1f}" width="110" height="{h}" fill="url(#sg-{gid})">
      <animate attributeName="x" values="{x - 140:.1f};{x + w + 40:.1f};{x + w + 40:.1f}"
        keyTimes="0;0.38;1" dur="{dur}" begin="{begin}" repeatCount="indefinite" />
    </rect>
  </g>"""


def extruded_panel(
    x: float, y: float, w: float, h: float, depth: float,
    accent: str, gid: str, rx: float = 16, sheen_dur: str = "", sheen_begin: str = "0s"
) -> str:
    sheen = sheen_sweep(x, y, w, h, rx, gid, sheen_dur, sheen_begin) if sheen_dur else ""
    perim = 2 * (w + h)
    tracer = (
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" rx="{rx}" fill="none" stroke="{accent}" '
        f'stroke-width="1.6" stroke-opacity="0.82" stroke-dasharray="42 {perim:.0f}">'
        f'<animate attributeName="stroke-dashoffset" values="{perim + 42:.0f};0" dur="{sheen_dur}" begin="{sheen_begin}" repeatCount="indefinite" />'
        f'</rect>'
    ) if sheen_dur else ""
    return f"""
  <g>
    <rect x="{x + depth * 0.5:.1f}" y="{y + depth + 6:.1f}" width="{w}" height="{h}" rx="{rx}" fill="#03050a" opacity="0.65" />
    <rect x="{x:.1f}" y="{y + depth:.1f}" width="{w}" height="{h}" rx="{rx}" fill="url(#slab-{gid})" stroke="{accent}" stroke-opacity="0.24" stroke-width="1" />
    <rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" rx="{rx}" fill="url(#face-{gid})" stroke="url(#rim-{gid})" stroke-width="1.4" />
    <line x1="{x + rx:.1f}" y1="{y + 1.5:.1f}" x2="{x + w - rx:.1f}" y2="{y + 1.5:.1f}" stroke="#ffffff" stroke-opacity="0.24" stroke-width="1" stroke-linecap="round" />
    <rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" rx="{rx}" fill="url(#glow-{gid})" />
    {sheen}
    {tracer}
  </g>"""


def panel_defs(gid: str, accent: str, top_dark: str = "#161d2b", bot_dark: str = "#0b1019") -> str:
    return f"""
    <linearGradient id="face-{gid}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{top_dark}" />
      <stop offset="100%" stop-color="{bot_dark}" />
    </linearGradient>
    <linearGradient id="slab-{gid}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.28" />
      <stop offset="100%" stop-color="#05080f" stop-opacity="0.95" />
    </linearGradient>
    <linearGradient id="rim-{gid}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.72" />
      <stop offset="45%" stop-color="#303a4f" stop-opacity="0.55" />
      <stop offset="100%" stop-color="{accent}" stop-opacity="0.22" />
    </linearGradient>
    <radialGradient id="glow-{gid}" cx="90%" cy="10%" r="60%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.18" />
      <stop offset="100%" stop-color="{accent}" stop-opacity="0" />
    </radialGradient>"""


def pulse_dot(cx: float, cy: float, r: float, color: str, dur: str = "2.4s", begin: str = "0s") -> str:
    return (
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * 2:.1f}" fill="{color}" opacity="0.25">'
        f'<animate attributeName="r" values="{r:.1f};{r * 2.6:.1f};{r:.1f}" dur="{dur}" begin="{begin}" repeatCount="indefinite" />'
        f'<animate attributeName="opacity" values="0.45;0.06;0.45" dur="{dur}" begin="{begin}" repeatCount="indefinite" />'
        f'</circle>'
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{color}" />'
    )


def extract_banner_jpeg() -> str:
    raw = (ROOT / "lofi_banner.svg").read_text(encoding="utf-8")
    m = re.search(r'(data:image/jpeg;base64,[^"]+)', raw)
    assert m, "No base64 JPEG found in lofi_banner.svg"
    return m.group(1)



def hero_status_typing() -> str:
    phrases = [
        ("building &amp; breaking things safely", 33, "#a6e22e"),
        ("hunting web vulns &amp; CTF flags", 29, "#58d5f5"),
        ("shipping 3D web &amp; local AI", 26, "#bc8cff"),
    ]
    prefix = "$ ./status.sh → "
    plen = 16
    cw = 7.45
    dur = "21s"
    clips, texts, cur_t, cur_x = [], [], [0.0], [4.0]
    for idx, (text_esc, n_chars, color) in enumerate(phrases):
        t_start = idx / 3.0
        t_type_end = t_start + 0.21
        t_hold_end = t_start + 0.315
        t_clear = t_start + 0.328
        total_chars = plen + n_chars
        kt = [0.0] if t_start > 0 else []
        wv = [0.0] if t_start > 0 else []
        for c in range(total_chars + 1):
            frac = t_start + (t_type_end - t_start) * (c / total_chars)
            w_px = c * cw + 2
            kt.append(frac)
            wv.append(w_px if c < total_chars else 480.0)
            if frac > cur_t[-1]:
                cur_t.append(frac)
                cur_x.append(2 + c * cw + 3)
        kt.extend([t_hold_end, t_clear])
        wv.extend([480.0, 0.0])
        if idx < 2:
            kt.append(1.0)
            wv.append(0.0)
        else:
            kt[-1] = 1.0
        kt_s = ";".join(f"{v:.4f}" for v in kt)
        wv_s = ";".join(f"{v:.1f}" for v in wv)
        clips.append(
            f'<clipPath id="heroStatus{idx}"><rect x="2" y="280" width="0" height="22">'
            f'<animate attributeName="width" calcMode="discrete" values="{wv_s}" keyTimes="{kt_s}" dur="{dur}" repeatCount="indefinite" />'
            f'</rect></clipPath>'
        )
        texts.append(
            f'<g clip-path="url(#heroStatus{idx})">'
            f'<text x="2" y="294" class="mono" font-size="12" fill="#6e7c94">{prefix}<tspan fill="{color}">{text_esc}</tspan></text>'
            f'</g>'
        )
    cur_t.append(1.0)
    cur_x.append(4.0)
    ct_s = ";".join(f"{v:.4f}" for v in cur_t)
    cx_s = ";".join(f"{v:.1f}" for v in cur_x)
    cursor = (
        f'<rect class="blink" x="4.0" y="283" width="7" height="13" rx="1" fill="#a6e22e">'
        f'<animate attributeName="x" calcMode="discrete" values="{cx_s}" keyTimes="{ct_s}" dur="{dur}" repeatCount="indefinite" />'
        f'</rect>'
    )
    return "".join(clips) + "".join(texts) + cursor

def build_hero(img_data: str) -> str:
    w, h = 1000, 400
    grid = perspective_grid(0, 265, 400, 1000, cols=18, rows=6, color="#58d5f5", opacity=0.18)
    cubes = (
        iso_cube(548, 86, 18, "#354b6e", "#16243d", "#0e182b", "#58d5f5", 0.9, "4.6s", 7.0)
        + iso_cube(934, 96, 14, "#4b3863", "#241933", "#181024", "#bc8cff", 0.82, "5.4s", 6.0)
        + iso_cube(526, 336, 11, "#2a4a24", "#152b13", "#0e1c0c", "#a6e22e", 0.8, "3.8s", 5.0)
    )
    stars = [
        (88, 46, 1.4, "#e6edf3", "3.1s"),
        (242, 30, 1.3, "#58d5f5", "2.4s"),
        (430, 58, 1.5, "#bc8cff", "3.8s"),
        (670, 34, 1.3, "#e6edf3", "2.9s"),
        (812, 44, 1.4, "#a6e22e", "3.4s"),
        (964, 184, 1.4, "#58d5f5", "2.7s"),
    ]
    star_svg = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}">'
        f'<animate attributeName="opacity" values="0.25;0.95;0.25" dur="{dur}" repeatCount="indefinite" />'
        f'</circle>'
        for x, y, r, col, dur in stars
    )
    # Floating bokeh sparks gently rising in depth
    sparks = "".join(
        f'<circle cx="{sx}" cy="{sy}" r="{sr}" fill="{col}">'
        f'<animate attributeName="cy" values="{sy};{sy - 55};{sy}" dur="{sd}" repeatCount="indefinite" />'
        f'<animate attributeName="opacity" values="0.05;0.75;0.05" dur="{sd}" repeatCount="indefinite" /></circle>'
        for sx, sy, sr, col, sd in [
            (118, 340, 1.6, "#58d5f5", "6.2s"), (310, 365, 1.8, "#a6e22e", "7.4s"),
            (476, 310, 1.5, "#bc8cff", "5.8s"), (545, 368, 2.0, "#f2c94c", "6.8s"),
            (724, 376, 1.6, "#ff5c8a", "5.4s"), (940, 344, 1.8, "#58d5f5", "6.6s"),
        ]
    )
    star_svg += sparks
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Rithish S P — 3D Portfolio Hero">
  <defs>
    <clipPath id="stageClip"><rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" /></clipPath>
    <clipPath id="portalClip"><rect x="0" y="0" width="322" height="252" rx="14" /></clipPath>
    <linearGradient id="bgGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#070a12" />
      <stop offset="52%" stop-color="#0d1322" />
      <stop offset="100%" stop-color="#080c14" />
    </linearGradient>
    <radialGradient id="orbCyan" cx="18%" cy="18%" r="48%">
      <stop offset="0%" stop-color="#58d5f5" stop-opacity="0.24" />
      <stop offset="100%" stop-color="#58d5f5" stop-opacity="0" />
    </radialGradient>
    <radialGradient id="orbPurple" cx="84%" cy="22%" r="46%">
      <stop offset="0%" stop-color="#bc8cff" stop-opacity="0.22" />
      <stop offset="100%" stop-color="#bc8cff" stop-opacity="0" />
    </radialGradient>
    <radialGradient id="orbLime" cx="70%" cy="88%" r="40%">
      <stop offset="0%" stop-color="#a6e22e" stop-opacity="0.16" />
      <stop offset="100%" stop-color="#a6e22e" stop-opacity="0" />
    </radialGradient>
    <linearGradient id="horizonGlow" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#58d5f5" stop-opacity="0" />
      <stop offset="50%" stop-color="#58d5f5" stop-opacity="0.6" />
      <stop offset="100%" stop-color="#bc8cff" stop-opacity="0" />
    </linearGradient>
    <linearGradient id="titleGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#ffffff" />
      <stop offset="65%" stop-color="#d7ecff" />
      <stop offset="100%" stop-color="#58d5f5" />
    </linearGradient>
    <linearGradient id="portalRim" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#58d5f5" stop-opacity="0.9" />
      <stop offset="50%" stop-color="#bc8cff" stop-opacity="0.55" />
      <stop offset="100%" stop-color="#a6e22e" stop-opacity="0.85" />
    </linearGradient>
    <linearGradient id="portalShade" x1="0" y1="0" x2="0" y2="1">
      <stop offset="55%" stop-color="#070a12" stop-opacity="0" />
      <stop offset="100%" stop-color="#070a12" stop-opacity="0.72" />
    </linearGradient>
    <filter id="softGlow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="5" result="b" />
      <feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge>
    </filter>
    <style>
      .mono {{ font-family: {MONO}; }}
      .sans {{ font-family: {SANS}; }}
      .blink {{ animation: bl 1s steps(1, end) infinite; }}
      @keyframes bl {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
    </style>
  </defs>

  <g clip-path="url(#stageClip)">
    <rect width="{w}" height="{h}" fill="url(#bgGrad)" />
    <rect width="{w}" height="{h}" fill="url(#orbCyan)" />
    <rect width="{w}" height="{h}" fill="url(#orbPurple)" />
    <rect width="{w}" height="{h}" fill="url(#orbLime)" />

    <line x1="0" y1="265" x2="{w}" y2="265" stroke="url(#horizonGlow)" stroke-width="1.6" filter="url(#softGlow)" />
    <!-- Horizon scanner pulse -->
    <circle cx="-40" cy="265" r="3.5" fill="#58d5f5" filter="url(#softGlow)">
      <animate attributeName="cx" values="-40;1040;-40" dur="8s" repeatCount="indefinite" />
    </circle>
    {grid}
    {star_svg}
    {cubes}

    <g transform="translate(56, 56)">
      <rect x="0" y="0" width="222" height="28" rx="14" fill="#132218" stroke="#a6e22e" stroke-opacity="0.6" stroke-width="1" />
      {pulse_dot(15, 14, 3.8, "#a6e22e", "2.2s")}
      {txt(28, 18, "1ST PLACE · ISACA CTF 2026", font_family=MONO, font_size="10.5", font_weight="700", fill="#a6e22e", letter_spacing="0.06em")}

      <text x="3" y="99" class="sans" font-size="64" font-weight="800" fill="#0d2a3d" letter-spacing="-0.03em">Rithish S P</text>
      <text x="1.5" y="97.5" class="sans" font-size="64" font-weight="800" fill="#193d57" letter-spacing="-0.03em">Rithish S P</text>
      <text x="0" y="96" class="sans" font-size="64" font-weight="800" fill="url(#titleGrad)" letter-spacing="-0.03em">Rithish S P</text>

      {txt(2, 130, "CYBERSECURITY ANALYST", font_family=MONO, font_size="12", font_weight="700", fill="#ff5c8a", letter_spacing="0.06em")}
      {txt(186, 130, "//", font_family=MONO, font_size="12", font_weight="700", fill="#6e7c94")}
      {txt(214, 130, "SOFTWARE DEVELOPER", font_family=MONO, font_size="12", font_weight="700", fill="#58d5f5", letter_spacing="0.06em")}
      {txt(2, 158, "Web exploitation, digital forensics & local-first AI systems.", font_size="15.5", fill="#aeb9cc")}
      {txt(2, 180, "B.E. CSE · Jerusalem College of Engineering, India", font_size="13.5", fill="#6e7c94")}

      <g transform="translate(0, 208)">
        <rect x="0" y="4" width="128" height="46" rx="11" fill="#080c14" stroke="#f2c94c" stroke-opacity="0.2" />
        <rect x="0" y="0" width="128" height="46" rx="11" fill="#181c28" stroke="#f2c94c" stroke-opacity="0.55" stroke-width="1" />
        {txt(16, 21, "3× PODIUM", font_family=MONO, font_size="12", font_weight="700", fill="#f2c94c")}
        {txt(16, 36, "2026 Awards", font_size="10.5", fill="#8b97ac")}

        <rect x="142" y="4" width="132" height="46" rx="11" fill="#080c14" stroke="#58d5f5" stroke-opacity="0.2" />
        <rect x="142" y="0" width="132" height="46" rx="11" fill="#131f2d" stroke="#58d5f5" stroke-opacity="0.55" stroke-width="1" />
        {txt(158, 21, "23 REPOS", font_family=MONO, font_size="12", font_weight="700", fill="#58d5f5")}
        {txt(158, 36, "Live & OSS", font_size="10.5", fill="#8b97ac")}

        <rect x="288" y="4" width="144" height="46" rx="11" fill="#080c14" stroke="#bc8cff" stroke-opacity="0.2" />
        <rect x="288" y="0" width="144" height="46" rx="11" fill="#1a172b" stroke="#bc8cff" stroke-opacity="0.55" stroke-width="1" />
        {txt(304, 21, "4× INTERN", font_family=MONO, font_size="12", font_weight="700", fill="#bc8cff")}
        {txt(304, 36, "Cybersec & SDE", font_size="10.5", fill="#8b97ac")}
      </g>

      {hero_status_typing()}
    </g>

    <!-- Levitating 3D tilted portrait portal -->
    <g transform="translate(592, 66) rotate(2.2 161 126)">
      <animateTransform attributeName="transform" type="translate" additive="sum" values="0,0;0,-5;0,0" dur="5.5s" repeatCount="indefinite" />
      <rect x="14" y="22" width="322" height="252" rx="16" fill="#020408" opacity="0.72" />
      <rect x="12" y="10" width="322" height="252" rx="14" fill="#122138" stroke="#58d5f5" stroke-opacity="0.4" stroke-width="1.2" />
      <rect x="6" y="5" width="322" height="252" rx="14" fill="#17142c" stroke="#bc8cff" stroke-opacity="0.35" stroke-width="1" />
      <g clip-path="url(#portalClip)">
        <image xlink:href="{img_data}" x="-180" y="-8" width="540" height="270" preserveAspectRatio="xMaxYMid slice" />
        <rect width="322" height="252" fill="url(#portalShade)" />
        <line x1="0" y1="0" x2="322" y2="0" stroke="#58d5f5" stroke-opacity="0.45" stroke-width="1.5">
          <animate attributeName="y1" values="-10;260;-10" dur="6.5s" repeatCount="indefinite" />
          <animate attributeName="y2" values="-10;260;-10" dur="6.5s" repeatCount="indefinite" />
        </line>
        <line x1="0" y1="1.5" x2="322" y2="1.5" stroke="#ffffff" stroke-opacity="0.45" stroke-width="2" />
        {txt(18, 224, "@Ritzz-09", font_family=MONO, font_size="12", font_weight="700", fill="#ffffff")}
        {txt(18, 240, "sec-node · india · online", font_family=MONO, font_size="10", fill="#a6e22e")}
        {pulse_dot(298, 230, 4, "#a6e22e", "2s")}
      </g>
      <rect x="0" y="0" width="322" height="252" rx="14" fill="none" stroke="url(#portalRim)" stroke-width="1.8" />
    </g>
  </g>

  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="#243044" stroke-width="1.4" />
</svg>
'''


def build_honors() -> str:
    w, h = 1000, 304
    grid = perspective_grid(0, 180, 304, 1000, cols=16, rows=5, color="#f2c94c", opacity=0.11)

    def pedestal(px: float, py: float, pw: float, ph: float, accent: str, rank: str, title: str, org: str, date: str, badge: str, dur: str) -> str:
        top_h = 26
        gid = f"pod-{rank}"
        return f"""
  <g>
    <ellipse cx="{px + pw / 2:.1f}" cy="{py + 6}" rx="{pw * 0.44:.1f}" ry="16" fill="{accent}" filter="url(#blur)">
      <animate attributeName="opacity" values="0.12;0.28;0.12" dur="{dur}" repeatCount="indefinite" />
    </ellipse>
    <polygon points="{px:.1f},{py} {px + pw:.1f},{py} {px + pw - 16:.1f},{py - top_h} {px + 16:.1f},{py - top_h}"
             fill="{accent}" fill-opacity="0.22" stroke="{accent}" stroke-opacity="0.7" stroke-width="1.2" />
    <rect x="{px:.1f}" y="{py}" width="{pw:.1f}" height="{ph}" rx="6" fill="url(#{gid})" stroke="{accent}" stroke-opacity="0.55" stroke-width="1.2" />
    <line x1="{px + 10:.1f}" y1="{py + 1.5}" x2="{px + pw - 10:.1f}" y2="{py + 1.5}" stroke="#ffffff" stroke-opacity="0.35" stroke-width="1.2" stroke-linecap="round" />

    <!-- Levitating rank badge -->
    <g>
      <animateTransform attributeName="transform" type="translate" values="0,0;0,-5;0,0" dur="{dur}" repeatCount="indefinite" />
      <rect x="{px + pw / 2 - 42:.1f}" y="{py - 44}" width="84" height="28" rx="14" fill="#0d1322" stroke="{accent}" stroke-width="1.5" />
      {txt(px + pw / 2, py - 25.5, badge, font_family=MONO, font_size="12", font_weight="800", fill=accent, text_anchor="middle", letter_spacing="0.06em")}
    </g>

    {txt(px + pw / 2, py + 34, title, font_size="16", font_weight="700", fill="#f1f5f9", text_anchor="middle")}
    {txt(px + pw / 2, py + 56, org, font_size="12", fill="#9aa7bd", text_anchor="middle")}
    {txt(px + pw / 2, py + 76, date, font_family=MONO, font_size="11", fill=accent, text_anchor="middle")}
  </g>"""

    sparks = "".join(
        f'<circle cx="{sx}" cy="{sy}" r="2" fill="{col}">'
        f'<animate attributeName="cy" values="{sy};{sy - 38};{sy}" dur="{dur}" repeatCount="indefinite" />'
        f'<animate attributeName="opacity" values="0;0.9;0" dur="{dur}" repeatCount="indefinite" />'
        f'</circle>'
        for sx, sy, col, dur in [
            (412, 118, "#f2c94c", "3.2s"), (586, 112, "#f2c94c", "2.8s"),
            (188, 152, "#a6e22e", "3.6s"), (810, 152, "#58d5f5", "3.4s"),
        ]
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="2026 Podium Honors Stage">
  <defs>
    <clipPath id="hClip"><rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" /></clipPath>
    <linearGradient id="hBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0b101b" />
      <stop offset="100%" stop-color="#070a12" />
    </linearGradient>
    <linearGradient id="pod-1" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#2c2411" /><stop offset="100%" stop-color="#0b0f18" />
    </linearGradient>
    <linearGradient id="pod-2" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#182615" /><stop offset="100%" stop-color="#0b0f18" />
    </linearGradient>
    <linearGradient id="pod-3" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#102330" /><stop offset="100%" stop-color="#0b0f18" />
    </linearGradient>
    <filter id="blur" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="12" /></filter>
  </defs>

  <g clip-path="url(#hClip)">
    <rect width="{w}" height="{h}" fill="url(#hBg)" />
    {grid}
    {txt(40, 38, "HONORS  ·  3D PODIUM STAGE", font_family=MONO, font_size="11.5", font_weight="700", fill="#f2c94c", letter_spacing="0.12em")}
    {txt(w - 40, 38, "VERIFIED CERTIFICATES BELOW ↓", font_family=MONO, font_size="10.5", fill="#6e7c94", text_anchor="end", letter_spacing="0.06em")}

    {sparks}
    {pedestal(52, 166, 276, 108, "#a6e22e", "2", "CYBER-X HUNT CTF", "DSCET Chennai · National Level", "24 Sep 2026", "3RD PRIZE", "4.2s")}
    {pedestal(348, 128, 304, 146, "#f2c94c", "1", "ISACA CTF 2026", "Secure AI Summit · FLAGGERS UNITED", "19 Sep 2026", "1ST PLACE", "3.4s")}
    {pedestal(672, 166, 276, 108, "#58d5f5", "3", "Competitive Programming", "HackerRank · Problem Solving", "17 May 2026", "3RD PLACE", "4.6s")}
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="#243044" stroke-width="1.4" />
</svg>
'''


def _icon_echo(cx: float, cy: float) -> str:
    pts = [(cx - 18, cy + 8), (cx, cy - 16), (cx + 22, cy - 6), (cx + 8, cy + 16), (cx - 10, cy - 4)]
    edges = [(0, 4), (4, 1), (1, 2), (2, 3), (3, 0), (4, 3)]
    s = "".join(
        f'<line x1="{pts[a][0]}" y1="{pts[a][1]}" x2="{pts[b][0]}" y2="{pts[b][1]}" stroke="#a6e22e" stroke-width="1.2" opacity="0.6" />'
        for a, b in edges
    )
    # Signal packet traveling along graph
    s += (
        f'<circle r="3" fill="#ffffff">'
        f'<animate attributeName="cx" values="{pts[0][0]};{pts[4][0]};{pts[1][0]};{pts[2][0]};{pts[3][0]};{pts[0][0]}" dur="4s" repeatCount="indefinite" />'
        f'<animate attributeName="cy" values="{pts[0][1]};{pts[4][1]};{pts[1][1]};{pts[2][1]};{pts[3][1]};{pts[0][1]}" dur="4s" repeatCount="indefinite" />'
        f'</circle>'
    )
    for x, y in pts:
        s += f'<circle cx="{x}" cy="{y}" r="4" fill="#132218" stroke="#a6e22e" stroke-width="1.5" />'
    return s


def _icon_findra(cx: float, cy: float) -> str:
    return (
        iso_cube(cx, cy - 4, 13, "#1b4353", "#0e2934", "#091b23", "#58d5f5", 0.9, "4s", 4.0)
        + iso_cube(cx + 16, cy + 10, 10, "#1c384a", "#10212d", "#0b1620", "#58d5f5", 0.78, "4.8s", 3.5)
        + f'<g><animateTransform attributeName="transform" type="translate" values="0,0;4,-3;0,0" dur="3.5s" repeatCount="indefinite" />'
          f'<circle cx="{cx - 12}" cy="{cy + 6}" r="11" fill="none" stroke="#a6e22e" stroke-width="1.8" />'
          f'<line x1="{cx - 4}" y1="{cy + 14}" x2="{cx + 3}" y2="{cy + 21}" stroke="#a6e22e" stroke-width="2" stroke-linecap="round" /></g>'
    )


def _icon_floatchat(cx: float, cy: float) -> str:
    return (
        f'<circle cx="{cx}" cy="{cy}" r="22" fill="#1b1429" stroke="#ff5c8a" stroke-width="1.5" opacity="0.9" />'
        f'<ellipse cx="{cx}" cy="{cy}" rx="22" ry="8" fill="none" stroke="#ff5c8a" stroke-width="1" opacity="0.7" />'
        f'<ellipse cx="{cx}" cy="{cy}" rx="10" ry="22" fill="none" stroke="#bc8cff" stroke-width="1" opacity="0.75">'
        f'<animate attributeName="rx" values="2;21;2" dur="5s" repeatCount="indefinite" /></ellipse>'
        + pulse_dot(cx + 8, cy - 8, 2.8, "#58d5f5", "2.1s")
        + pulse_dot(cx - 10, cy + 5, 2.4, "#a6e22e", "2.7s", "0.8s")
    )


def _icon_slythexa(cx: float, cy: float) -> str:
    return (
        f'<ellipse cx="{cx}" cy="{cy + 6}" rx="25" ry="12" fill="none" stroke="#f5a623" stroke-width="1.1">'
        f'<animate attributeName="rx" values="8;26;8" dur="3s" repeatCount="indefinite" />'
        f'<animate attributeName="ry" values="4;13;4" dur="3s" repeatCount="indefinite" />'
        f'<animate attributeName="opacity" values="0.9;0.1;0.9" dur="3s" repeatCount="indefinite" /></ellipse>'
        f'<ellipse cx="{cx}" cy="{cy + 2}" rx="16" ry="8" fill="none" stroke="#f5a623" stroke-width="1.2" opacity="0.7" />'
        f'<ellipse cx="{cx}" cy="{cy - 2}" rx="7" ry="4" fill="#f5a623" fill-opacity="0.25" stroke="#f5a623" stroke-width="1.3" />'
        f'<line x1="{cx}" y1="{cy - 18}" x2="{cx}" y2="{cy + 18}" stroke="#f5a623" stroke-width="0.9" opacity="0.4" />'
        + pulse_dot(cx + 12, cy - 6, 2.8, "#a6e22e", "1.8s")
    )


def _icon_museum(cx: float, cy: float) -> str:
    return (
        iso_cube(cx, cy + 12, 14, "#2d234a", "#19132e", "#100c20", "#bc8cff", 0.85)
        + iso_cube(cx, cy - 10, 9, "#483a75", "#261d42", "#1a132e", "#e6d8ff", 0.95, "3.6s", 5.5)
    )


def _icon_aizen(cx: float, cy: float) -> str:
    dots = ""
    for k, (dx, col, beg) in enumerate([(-1, "#a6e22e", "0s"), (6, "#58d5f5", "0.3s"), (13, "#bc8cff", "0.6s")]):
        dots += (
            f'<circle cx="{cx + dx}" cy="{cy + 5}" r="2.3" fill="{col}">'
            f'<animate attributeName="opacity" values="0.25;1;0.25" dur="1.4s" begin="{beg}" repeatCount="indefinite" />'
            f'<animate attributeName="cy" values="{cy + 5};{cy + 2};{cy + 5}" dur="1.4s" begin="{beg}" repeatCount="indefinite" />'
            f'</circle>'
        )
    return (
        f'<rect x="{cx - 18}" y="{cy - 14}" width="32" height="22" rx="6" fill="#0f2530" stroke="#58d5f5" stroke-opacity="0.5" stroke-width="1.2" />'
        f'<rect x="{cx - 10}" y="{cy - 6}" width="32" height="22" rx="6" fill="#131f2e" stroke="#58d5f5" stroke-width="1.5" />'
        + dots
    )


def _icon_lifexp(cx: float, cy: float) -> str:
    return (
        iso_cube(cx - 16, cy + 12, 8, "#1c3821", "#102114", "#0a160c", "#a6e22e", 0.85, "3.2s", 3.0)
        + iso_cube(cx, cy + 4, 9, "#244729", "#142a18", "#0d1c10", "#a6e22e", 0.9, "3.2s", 4.5)
        + iso_cube(cx + 16, cy - 6, 10, "#315f33", "#19351e", "#102413", "#a6e22e", 0.95, "3.2s", 6.0)
    )


def _icon_codicraft(cx: float, cy: float) -> str:
    return (
        f'<g><animateTransform attributeName="transform" type="scale" additive="sum" values="1;1.06;1" dur="3s" repeatCount="indefinite" />'
        f'<polygon points="{cx},{cy - 22} {cx + 22},{cy} {cx},{cy + 22} {cx - 22},{cy}" fill="#241e11" stroke="#f2c94c" stroke-width="1.3" opacity="0.9">'
        f'<animate attributeName="stroke-opacity" values="0.45;1;0.45" dur="2.6s" repeatCount="indefinite" /></polygon></g>'
        + txt(cx, cy + 5, "</>", font_family=MONO, font_size="13", font_weight="700", fill="#f2c94c", text_anchor="middle")
    )


def build_experience() -> str:
    w, h = 1000, 404
    grid = perspective_grid(0, 100, 404, 1000, cols=16, rows=6, color="#bc8cff", opacity=0.09)
    roles = [
        ("e1", 40, 66, "#bc8cff", "INTERN 01", "ELEVATE", "SDE Intern · Dec 2026–Jan 2027",
         "Built CredVault — full-stack certificate",
         "issuing & verification platform with",
         "admin auth & persistent SQLite REST API.",
         "CERT: ELVT-CERT-J2H7U · Python · SQLite", "0s"),
        ("e2", 514, 66, "#a6e22e", "INTERN 02", "EdVyro", "Cybersec Intern · 1–31 Oct 2026",
         "5-task virtual cybersecurity internship:",
         "STRIDE threat modeling, risk registers,",
         "vulnerability analysis & hardening.",
         "CERT: EDV-OCT26TOOCT26-057 · STRIDE", "1.6s"),
        ("e3", 40, 234, "#58d5f5", "INTERN 03", "Networkwalks", "Cybersec Intern · 20 Dec 2026",
         "Practical networking & security modules",
         "covering traffic analysis, topology labs",
         "and structured weekly technical writeups.",
         "CERT NO: NW-83-L9M · Traffic · SecOps", "3.2s"),
        ("e4", 514, 234, "#f5a623", "INTERN 04", "Thiranex", "Cybersec Intern · Nov–Dec 2026",
         "Built password strength analyzer with",
         "entropy scoring, salted scrypt SQLite",
         "reuse checks, unit tests & Web UI.",
         "CERT: THX-NOV2626-324 · scrypt · Tests", "4.8s"),
    ]
    defs = "".join(panel_defs(r[0], r[3]) for r in roles)
    parts = []
    for gid, x, y, acc, tag, org, role, l1, l2, l3, stack, beg in roles:
        cw, ch = 446, 142
        parts.append(extruded_panel(x, y, cw, ch, 8, acc, gid, 14, "7s", beg))
        parts.append(pulse_dot(x + 22, y + 26, 3.6, acc, "2.8s", beg))
        parts.append(txt(x + 34, y + 30, tag, font_family=MONO, font_size="10", font_weight="700", fill=acc, letter_spacing="0.08em"))
        parts.append(txt(x + cw - 20, y + 30, role, font_family=MONO, font_size="10.5", fill="#7d8ba3", text_anchor="end"))
        parts.append(txt(x + 22, y + 58, org, font_size="20", font_weight="800", fill="#f1f5f9", letter_spacing="-0.02em"))
        parts.append(txt(x + 22, y + 79, l1, font_size="12.2", fill="#9aa7bd"))
        parts.append(txt(x + 22, y + 95, l2, font_size="12.2", fill="#9aa7bd"))
        parts.append(txt(x + 22, y + 111, l3, font_size="12.2", fill="#9aa7bd"))
        parts.append(txt(x + 22, y + 130, stack, font_family=MONO, font_size="10.5", fill=acc))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="4 Internships 3D Experience Stage">
  <defs>
    <clipPath id="eClip"><rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" /></clipPath>
    <linearGradient id="eBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#070a12" />
      <stop offset="50%" stop-color="#0f1022" />
      <stop offset="100%" stop-color="#070a12" />
    </linearGradient>
    {defs}
  </defs>
  <g clip-path="url(#eClip)">
    <rect width="{w}" height="{h}" fill="url(#eBg)" />
    {grid}
    {txt(40, 38, "EXPERIENCE  ·  4 INTERNSHIPS", font_family=MONO, font_size="11.5", font_weight="700", fill="#bc8cff", letter_spacing="0.12em")}
    {txt(w - 40, 38, "1× SDE  ·  3× CYBERSECURITY", font_family=MONO, font_size="10.5", fill="#6e7c94", text_anchor="end", letter_spacing="0.06em")}
    {"".join(parts)}
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="#243044" stroke-width="1.4" />
</svg>
'''


def build_projects() -> str:
    w, h = 1000, 446
    grid = perspective_grid(0, 120, 446, 1000, cols=16, rows=7, color="#58d5f5", opacity=0.09)
    cards = [
        ("c1", 40, 62, "#a6e22e", "01", "ECHO", "LIVE · VERCEL",
         "Evidence continuity graph for cybercrime",
         "reconstruction & integrity verification.",
         "Python · Neon Postgres · Graphs", _icon_echo, "0s"),
        ("c2", 514, 62, "#58d5f5", "02", "Findra", "LOCAL AI",
         "Search messy folders by meaning, quotes,",
         "or OCR text — locally in English & Tamil.",
         "Python · Embeddings · OCR", _icon_findra, "1.5s"),
        ("c3", 40, 254, "#ff5c8a", "03", "FloatChat", "4D WEBGL",
         "Conversational ARGO ocean intelligence",
         "with sub-10ms DuckDB analytics.",
         "TypeScript · React · FastAPI · DuckDB", _icon_floatchat, "3.0s"),
        ("c4", 514, 254, "#f5a623", "04", "Slythexa", "SECURITY",
         "Modular Python network recon with port",
         "scanning, banners & JSON reporting.",
         "Python · Sockets · Threading", _icon_slythexa, "4.5s"),
    ]
    defs = "".join(panel_defs(c[0], c[3]) for c in cards)
    rendered = []
    for gid, x, y, acc, idx, title, badge, l1, l2, stack, icon_fn, beg in cards:
        cw, ch = 446, 162
        bw = max(68, len(badge) * 7 + 22)
        rendered.append(extruded_panel(x, y, cw, ch, 8, acc, gid, 15, "6.5s", beg))
        rendered.append(f'<g>{icon_fn(x + cw - 52, y + 76)}</g>')
        rendered.append(txt(x + 24, y + 36, idx, font_family=MONO, font_size="11", font_weight="700", fill=acc))
        rendered.append(txt(x + 48, y + 38, title, font_size="21", font_weight="800", fill="#f1f5f9", letter_spacing="-0.02em"))
        rendered.append(f'<rect x="{x + cw - bw - 20:.1f}" y="{y + 18}" width="{bw:.1f}" height="22" rx="11" fill="#0b1019" stroke="{acc}" stroke-opacity="0.6" stroke-width="1" />')
        rendered.append(txt(x + cw - bw / 2 - 20, y + 32.5, badge, font_family=MONO, font_size="9.5", font_weight="700", fill=acc, text_anchor="middle", letter_spacing="0.06em"))
        rendered.append(txt(x + 24, y + 72, l1, font_size="13", fill="#9aa7bd"))
        rendered.append(txt(x + 24, y + 92, l2, font_size="13", fill="#9aa7bd"))
        rendered.append(f'<line x1="{x + 24}" y1="{y + 118}" x2="{x + cw - 24}" y2="{y + 118}" stroke="#1f293a" stroke-width="1" />')
        rendered.append(txt(x + 24, y + 140, stack, font_family=MONO, font_size="11", fill=acc))
        rendered.append(txt(x + cw - 24, y + 140, "OPEN ↗", font_family=MONO, font_size="10.5", font_weight="700", fill="#7d8ba3", text_anchor="end"))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Flagship 3D Projects Showcase">
  <defs>
    <clipPath id="pClip"><rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" /></clipPath>
    <linearGradient id="pBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#070a12" />
      <stop offset="50%" stop-color="#0c1220" />
      <stop offset="100%" stop-color="#070a12" />
    </linearGradient>
    {defs}
  </defs>
  <g clip-path="url(#pClip)">
    <rect width="{w}" height="{h}" fill="url(#pBg)" />
    {grid}
    {txt(40, 38, "FLAGSHIP PROJECTS  ·  3D GLASS DECK", font_family=MONO, font_size="11.5", font_weight="700", fill="#58d5f5", letter_spacing="0.12em")}
    {txt(w - 40, 38, "CLICK ANY LINK BELOW TO EXPLORE →", font_family=MONO, font_size="10.5", fill="#6e7c94", text_anchor="end", letter_spacing="0.06em")}
    {"".join(rendered)}
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="#243044" stroke-width="1.4" />
</svg>
'''


def build_more_builds() -> str:
    w, h = 1000, 424
    grid = perspective_grid(0, 110, 424, 1000, cols=16, rows=6, color="#a6e22e", opacity=0.08)
    cards = [
        ("m1", 40, 62, "#bc8cff", "05", "Museum of Almost", "3D WEB · LIVE",
         "Tiny editorial 3D museum for unfinished",
         "ideas with afterlives — hosted on Embarko.",
         "HTML · Three.js · Static JS", _icon_museum, "0.4s"),
        ("m2", 514, 62, "#58d5f5", "06", "Aizen", "LOCAL AI",
         "Local-first AI chat UI with Ollama discovery",
         "(WhiteRabbit Neo 7B) + optional Groq API.",
         "Python · FastAPI · Ollama", _icon_aizen, "1.9s"),
        ("m3", 40, 242, "#a6e22e", "07", "Life-XP", "LIVE · VERCEL",
         "Gamified habit & life-management RPG with",
         "live streak rewards & responsive tracking.",
         "TypeScript · React · Next.js", _icon_lifexp, "3.4s"),
        ("m4", 514, 242, "#f2c94c", "08", "Codi Craft", "AI TOOL",
         "AI-powered coding assistant prototype for",
         "generating, fixing & explaining code.",
         "JavaScript · Flask · Groq API", _icon_codicraft, "4.9s"),
    ]
    defs = "".join(panel_defs(c[0], c[3]) for c in cards)
    rendered = []
    for gid, x, y, acc, idx, title, badge, l1, l2, stack, icon_fn, beg in cards:
        cw, ch = 446, 152
        bw = max(68, len(badge) * 7 + 22)
        rendered.append(extruded_panel(x, y, cw, ch, 8, acc, gid, 15, "6.8s", beg))
        rendered.append(f'<g>{icon_fn(x + cw - 54, y + 76)}</g>')
        rendered.append(txt(x + 24, y + 35, idx, font_family=MONO, font_size="11", font_weight="700", fill=acc))
        rendered.append(txt(x + 48, y + 36, title, font_size="19", font_weight="800", fill="#f1f5f9", letter_spacing="-0.02em"))
        rendered.append(f'<rect x="{x + cw - bw - 20:.1f}" y="{y + 18}" width="{bw:.1f}" height="21" rx="10.5" fill="#0b1019" stroke="{acc}" stroke-opacity="0.6" stroke-width="1" />')
        rendered.append(txt(x + cw - bw / 2 - 20, y + 32, badge, font_family=MONO, font_size="9", font_weight="700", fill=acc, text_anchor="middle", letter_spacing="0.06em"))
        rendered.append(txt(x + 24, y + 68, l1, font_size="12.5", fill="#9aa7bd"))
        rendered.append(txt(x + 24, y + 87, l2, font_size="12.5", fill="#9aa7bd"))
        rendered.append(f'<line x1="{x + 24}" y1="{y + 111}" x2="{x + cw - 24}" y2="{y + 111}" stroke="#1f293a" stroke-width="1" />')
        rendered.append(txt(x + 24, y + 132, stack, font_family=MONO, font_size="11", fill=acc))
        rendered.append(txt(x + cw - 24, y + 132, "OPEN ↗", font_family=MONO, font_size="10.5", font_weight="700", fill="#7d8ba3", text_anchor="end"))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="More Signature 3D Builds Deck">
  <defs>
    <clipPath id="mClip"><rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" /></clipPath>
    <linearGradient id="mBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#070a12" />
      <stop offset="50%" stop-color="#0c1518" />
      <stop offset="100%" stop-color="#070a12" />
    </linearGradient>
    {defs}
  </defs>
  <g clip-path="url(#mClip)">
    <rect width="{w}" height="{h}" fill="url(#mBg)" />
    {grid}
    {txt(40, 38, "MORE BUILDS  ·  3D SHOWCASE", font_family=MONO, font_size="11.5", font_weight="700", fill="#a6e22e", letter_spacing="0.12em")}
    {txt(w - 40, 38, "3D WEB  ·  LOCAL AI  ·  APPS", font_family=MONO, font_size="10.5", fill="#6e7c94", text_anchor="end", letter_spacing="0.06em")}
    {"".join(rendered)}
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="#243044" stroke-width="1.4" />
</svg>
'''


def build_labs() -> str:
    w, h = 1000, 332
    grid = perspective_grid(0, 90, 332, 1000, cols=16, rows=5, color="#ff5c8a", opacity=0.08)
    labs = [
        ("l1", "#f2c94c", "CTF", "ctf-writeups", "Shaastra CTF · NU11 H0R1Z0N"),
        ("l2", "#58d5f5", "TRAFFIC", "Packet-sniffer", "Raw frames & IP protocol parser"),
        ("l3", "#a6e22e", "RECON", "Port-scanner", "Mini-Nmap TCP flag discovery"),
        ("l4", "#f5a623", "INPUT", "Key-logger", "Sessionized input event monitor"),
        ("l5", "#ff5c8a", "CRYPTO", "Password-cracker", "MD5 / SHA-1 / SHA-256 + salt"),
        ("l6", "#bc8cff", "AUDIT", "Password-analyzer", "Entropy & strength evaluation"),
        ("l7", "#58d5f5", "NETSEC", "Reverse-shell", "Client-server socket lab"),
        ("l8", "#f5a623", "MALWARE", "Malware-simulator", "Behavior & signature testbed"),
    ]
    defs = "".join(panel_defs(l[0], l[1]) for l in labs)
    parts = []
    cw, ch, gap = 218, 106, 16
    for i, (gid, acc, tag, name, desc) in enumerate(labs):
        col = i % 4
        row = i // 4
        x = 40 + col * (cw + gap)
        y = 66 + row * (ch + 24)
        beg = f"{i * 0.45:.2f}s"
        parts.append(extruded_panel(x, y, cw, ch, 7, acc, gid, 13))
        parts.append(pulse_dot(x + 18, y + 24, 3.2, acc, "3.2s", beg))
        parts.append(txt(x + 28, y + 27.5, tag, font_family=MONO, font_size="9.5", font_weight="700", fill=acc, letter_spacing="0.08em"))
        parts.append(txt(x + 16, y + 58, name, font_family=MONO, font_size="13", font_weight="700", fill="#f1f5f9"))
        parts.append(txt(x + 16, y + 80, desc, font_size="11.2", fill="#8b97ac"))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="3D Security Labs and CTF Command Center">
  <defs>
    <clipPath id="lClip"><rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" /></clipPath>
    <linearGradient id="lBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#070a12" />
      <stop offset="50%" stop-color="#140d18" />
      <stop offset="100%" stop-color="#070a12" />
    </linearGradient>
    {defs}
  </defs>
  <g clip-path="url(#lClip)">
    <rect width="{w}" height="{h}" fill="url(#lBg)" />
    {grid}
    {txt(40, 38, "SECURITY LABS & WRITEUPS  ·  8 MODULES", font_family=MONO, font_size="11.5", font_weight="700", fill="#ff5c8a", letter_spacing="0.12em")}
    {txt(w - 40, 38, "OFFENSIVE  ·  DEFENSIVE  ·  CTF", font_family=MONO, font_size="10.5", fill="#6e7c94", text_anchor="end", letter_spacing="0.06em")}
    {"".join(parts)}
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="#243044" stroke-width="1.4" />
</svg>
'''


def _header_bar(gid: str, accent: str, left_txt: str, right_txt: str, label: str) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 46" width="1000" height="46" role="img" aria-label="{escape(label)}">
  <defs>
    <linearGradient id="{gid}Bg" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#101322" /><stop offset="50%" stop-color="#0a0e18" /><stop offset="100%" stop-color="#101322" />
    </linearGradient>
  </defs>
  <rect x="0.75" y="0.75" width="998.5" height="44.5" rx="14" fill="url(#{gid}Bg)" stroke="{accent}" stroke-opacity="0.45" stroke-width="1.2" />
  {pulse_dot(26, 23, 3.6, accent, "2.2s")}
  {txt(42, 27, left_txt, font_family=MONO, font_size="11.5", font_weight="700", fill=accent, letter_spacing="0.12em")}
  {txt(972, 27, right_txt, font_family=MONO, font_size="10", fill="#8b97ac", text_anchor="end", letter_spacing="0.06em")}
</svg>
'''


def _render_4col_cards(prefix: str, rows: list[tuple[str, str, str, str, str, str]]) -> dict[str, str]:
    out: dict[str, str] = {}
    cw, ch = 240, 128
    for idx, (fname, acc, tag, name, l1, l2) in enumerate(rows):
        gid = f"{prefix}{idx}"
        beg = f"{idx * 0.45:.2f}s"
        card = extruded_panel(4, 4, cw - 8, ch - 12, 7, acc, gid, 14, "6.5s", beg)
        out[fname] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {cw} {ch}" width="{cw}" height="{ch}" role="img" aria-label="{escape(name)} Module">
  <defs>{panel_defs(gid, acc)}</defs>
  {card}
  {pulse_dot(22, 24, 3.2, acc, "2.8s", beg)}
  {txt(34, 28, tag, font_family=MONO, font_size="9.5", font_weight="700", fill=acc, letter_spacing="0.08em")}
  {txt(cw - 18, 28, "OPEN ↗", font_family=MONO, font_size="8.5", font_weight="700", fill="#7d8ba3", text_anchor="end")}
  {txt(18, 58, name, font_family=MONO, font_size="13.5", font_weight="800", fill="#ffffff")}
  {txt(18, 81, l1, font_size="11.2", fill="#9aa7bd")}
  {txt(18, 99, l2, font_size="10.8", fill="#7d8ba3")}
</svg>
'''
    return out


def _render_2col_deck_cards(prefix: str, rows: list[tuple]) -> dict[str, str]:
    out: dict[str, str] = {}
    cw, ch = 468, 174
    for i, (fname, acc, idx, title, badge, l1, l2, stack, icon_fn, beg) in enumerate(rows):
        gid = f"{prefix}{i}"
        bw = max(72, len(badge) * 7 + 22)
        card = extruded_panel(4, 4, cw - 8, ch - 12, 8, acc, gid, 15, "6.5s", beg)
        out[fname] = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {cw} {ch}" width="{cw}" height="{ch}" role="img" aria-label="{escape(title)} Repository">
  <defs>{panel_defs(gid, acc)}</defs>
  {card}
  <g>{icon_fn(cw - 56, 82)}</g>
  {txt(24, 38, idx, font_family=MONO, font_size="11", font_weight="700", fill=acc)}
  {txt(48, 40, title, font_size="21", font_weight="800", fill="#ffffff", letter_spacing="-0.02em")}
  <rect x="{cw - bw - 22:.1f}" y="20" width="{bw:.1f}" height="22" rx="11" fill="#0b1019" stroke="{acc}" stroke-opacity="0.65" stroke-width="1" />
  {txt(cw - bw / 2 - 22, 34.5, badge, font_family=MONO, font_size="9.5", font_weight="700", fill=acc, text_anchor="middle", letter_spacing="0.06em")}
  {txt(24, 74, l1, font_size="13", fill="#9aa7bd")}
  {txt(24, 94, l2, font_size="13", fill="#9aa7bd")}
  <line x1="24" y1="120" x2="{cw - 24}" y2="120" stroke="#1f293a" stroke-width="1" />
  {txt(24, 143, stack, font_family=MONO, font_size="11", fill=acc)}
  {txt(cw - 24, 143, "OPEN REPO ↗", font_family=MONO, font_size="10.5", font_weight="700", fill="#7d8ba3", text_anchor="end")}
</svg>
'''
    return out


def build_split_decks() -> dict[str, str]:
    """Generate headers + individually clickable 3D cards for Security Labs, Dev Systems, Flagship Projects & More Builds."""
    out: dict[str, str] = {}
    out["labs-header-3d.svg"] = _header_bar("lh", "#ff5c8a", "SECURITY LABS & WRITEUPS  ·  8 CLICKABLE MODULES", "CLICK ANY MODULE TO OPEN REPO ↗", "Security Labs Header")
    out["dev-header-3d.svg"] = _header_bar("dh", "#58d5f5", "SOFTWARE ENGINEERING  ·  8 PRODUCTION SYSTEMS", "CLICK ANY SYSTEM TO OPEN REPO ↗", "Software Engineering Header")
    out["projects-header-3d.svg"] = _header_bar("ph", "#58d5f5", "FLAGSHIP PROJECTS  ·  3D GLASS DECK", "CLICK ANY CARD TO OPEN REPO ↗", "Flagship Projects Header")
    out["builds-header-3d.svg"] = _header_bar("bh", "#a6e22e", "MORE BUILDS  ·  3D SHOWCASE", "CLICK ANY CARD TO OPEN REPO ↗", "More Builds Header")

    out.update(_render_4col_cards("lc", [
        ("lab-01.svg", "#f2c94c", "CTF", "ctf-writeups", "Shaastra CTF · NU11 H0R1Z0N", "Exploit & forensics writeups"),
        ("lab-02.svg", "#58d5f5", "TRAFFIC", "Packet-sniffer", "Raw frames & IP protocol parser", "Live socket packet inspection"),
        ("lab-03.svg", "#a6e22e", "RECON", "Port-scanner", "Mini-Nmap TCP flag discovery", "Multi-threaded host probing"),
        ("lab-04.svg", "#f5a623", "INPUT", "Key-logger", "Sessionized input event monitor", "Controlled endpoint lab"),
        ("lab-05.svg", "#ff5c8a", "CRYPTO", "Password-cracker", "MD5 / SHA-1 / SHA-256 + salt", "Dictionary & hash audit suite"),
        ("lab-06.svg", "#bc8cff", "AUDIT", "Password-analyzer", "Entropy & strength evaluation", "Policy & reuse diagnostics"),
        ("lab-07.svg", "#58d5f5", "NETSEC", "Reverse-shell", "Client-server socket lab", "Red-team command session study"),
        ("lab-08.svg", "#f5a623", "MALWARE", "Malware-simulator", "Behavior & signature testbed", "Safe detection payload drills"),
    ]))

    out.update(_render_4col_cards("dc", [
        ("dev-01.svg", "#58d5f5", "4D WEBGL", "FloatChat", "ARGO ocean telemetry globe", "DuckDB sub-10ms analytics"),
        ("dev-02.svg", "#bc8cff", "THREE.JS", "Museum of Almost", "Walkable 3D interactive gallery", "Live web showcase on Embarko"),
        ("dev-03.svg", "#a6e22e", "GRAPH DB", "ECHO", "Evidence continuity graph app", "Deployed live on Vercel + Neon"),
        ("dev-04.svg", "#f2c94c", "LOCAL RAG", "Findra", "Semantic + Tamil/EN OCR search", "Local-first folder indexer"),
        ("dev-05.svg", "#bc8cff", "FULL-STACK", "CredVault", "Cert issue & verify platform", "ELEVATE SDE · REST + SQLite"),
        ("dev-06.svg", "#58d5f5", "AI CHAT", "Aizen", "Ollama 7B discovery + Groq API", "FastAPI local-first voice UI"),
        ("dev-07.svg", "#a6e22e", "NEXT.JS", "Life-XP", "Gamified habit tracking RPG", "Live TypeScript + React build"),
        ("dev-08.svg", "#f5a623", "CODE AI", "Codi Craft", "Prompt-to-code Flask assistant", "Automated snippets & fixes"),
    ]))

    out.update(_render_2col_deck_cards("pc", [
        ("proj-01.svg", "#a6e22e", "01", "ECHO", "LIVE · VERCEL", "Evidence continuity graph for cybercrime", "reconstruction & integrity verification.", "Python · Neon Postgres · Graphs", _icon_echo, "0s"),
        ("proj-02.svg", "#58d5f5", "02", "Findra", "LOCAL AI", "Search messy folders by meaning, quotes,", "or OCR text — locally in English & Tamil.", "Python · Embeddings · OCR", _icon_findra, "1.5s"),
        ("proj-03.svg", "#ff5c8a", "03", "FloatChat", "4D WEBGL", "Conversational ARGO ocean intelligence", "with sub-10ms DuckDB analytics.", "TypeScript · React · FastAPI · DuckDB", _icon_floatchat, "3.0s"),
        ("proj-04.svg", "#f5a623", "04", "Slythexa", "SECURITY", "Modular Python network recon with port", "scanning, banners & JSON reporting.", "Python · Sockets · Threading", _icon_slythexa, "4.5s"),
    ]))

    out.update(_render_2col_deck_cards("mc", [
        ("build-05.svg", "#bc8cff", "05", "Museum of Almost", "3D WEB · LIVE", "Tiny editorial 3D museum for unfinished", "ideas with afterlives — hosted on Embarko.", "HTML · Three.js · Static JS", _icon_museum, "0.4s"),
        ("build-06.svg", "#58d5f5", "06", "Aizen", "LOCAL AI", "Local-first AI chat UI with Ollama discovery", "(WhiteRabbit Neo 7B) + optional Groq API.", "Python · FastAPI · Ollama", _icon_aizen, "1.9s"),
        ("build-07.svg", "#a6e22e", "07", "Life-XP", "LIVE · VERCEL", "Gamified habit & life-management RPG with", "live streak rewards & responsive tracking.", "TypeScript · React · Next.js", _icon_lifexp, "3.4s"),
        ("build-08.svg", "#f2c94c", "08", "Codi Craft", "AI TOOL", "AI-powered coding assistant prototype for", "generating, fixing & explaining code.", "JavaScript · Flask · Groq API", _icon_codicraft, "4.9s"),
    ]))
    return out


def build_pipeline() -> str:
    w, h = 1000, 198
    grid = perspective_grid(0, 72, 198, 1000, cols=18, rows=4, color="#58d5f5", opacity=0.09)
    steps = [
        ("n1", "#58d5f5", "01", "RECON", "Nmap · Slythexa"),
        ("n2", "#ff5c8a", "02", "EXPLOIT", "Burp · ffuf · OWASP"),
        ("n3", "#f2c94c", "03", "FORENSICS", "Wireshark · PCAP"),
        ("n4", "#a6e22e", "04", "BUILD", "Python · FastAPI · TS"),
        ("n5", "#bc8cff", "05", "DEFEND", "STRIDE · Hardening"),
    ]
    defs = "".join(panel_defs(s[0], s[1]) for s in steps)
    parts = []
    bw, gap = 164, 25
    start_x = 40
    x_start = start_x + bw / 2
    x_end = start_x + 4 * (bw + gap) + bw / 2
    parts.append(f'<line x1="{x_start}" y1="112" x2="{x_end}" y2="112" stroke="#58d5f5" stroke-width="2" stroke-opacity="0.35" stroke-dasharray="5 5" />')
    # Live data pulse shooting along pipeline
    parts.append(
        f'<circle cx="{x_start}" cy="112" r="5" fill="#a6e22e" opacity="0.9">'
        f'<animate attributeName="cx" values="{x_start};{x_end};{x_start}" dur="5s" repeatCount="indefinite" />'
        f'</circle>'
    )
    for i, (gid, acc, num, title, sub) in enumerate(steps):
        x = start_x + i * (bw + gap)
        y = 66
        parts.append(f'<g><animateTransform attributeName="transform" type="translate" values="0,0;0,-4;0,0" dur="4s" begin="{i * 0.5:.1f}s" repeatCount="indefinite" />')
        parts.append(extruded_panel(x, y, bw, 92, 7, acc, gid, 13))
        parts.append(txt(x + bw / 2, y + 26, num, font_family=MONO, font_size="10.5", font_weight="700", fill=acc, text_anchor="middle", letter_spacing="0.1em"))
        parts.append(txt(x + bw / 2, y + 50, title, font_family=MONO, font_size="14", font_weight="800", fill="#f1f5f9", text_anchor="middle", letter_spacing="0.06em"))
        parts.append(txt(x + bw / 2, y + 72, sub, font_size="11", fill="#8b97ac", text_anchor="middle"))
        parts.append('</g>')
        if i < len(steps) - 1:
            ax = x + bw + gap / 2
            parts.append(txt(ax, y + 50, "›", font_family=MONO, font_size="20", fill=acc, text_anchor="middle"))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Security and Engineering Methodology Pipeline">
  <defs>
    <clipPath id="plClip"><rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" /></clipPath>
    <linearGradient id="plBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#070a12" />
      <stop offset="50%" stop-color="#0c1322" />
      <stop offset="100%" stop-color="#070a12" />
    </linearGradient>
    {defs}
  </defs>
  <g clip-path="url(#plClip)">
    <rect width="{w}" height="{h}" fill="url(#plBg)" />
    {grid}
    {txt(40, 38, "WORKFLOW  ·  HOW I OPERATE", font_family=MONO, font_size="11.5", font_weight="700", fill="#58d5f5", letter_spacing="0.12em")}
    {txt(w - 40, 38, "END-TO-END SECURITY & ENGINEERING", font_family=MONO, font_size="10.5", fill="#6e7c94", text_anchor="end", letter_spacing="0.06em")}
    {"".join(parts)}
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="#243044" stroke-width="1.4" />
</svg>
'''


def build_security_arsenal() -> str:
    w, h = 1000, 326
    grid = perspective_grid(0, 90, 326, 1000, cols=16, rows=5, color="#bc8cff", opacity=0.09)
    slabs = [
        ("s1", 40, 62, 218, 224, "#ff5c8a", "SECURITY & RECON", [
            "Kali Linux", "Burp Suite", "Wireshark · PCAP", "Nmap · ffuf", "OWASP Top 10", "CyberChef · Binwalk"
        ], "0s"),
        ("s2", 274, 62, 218, 224, "#a6e22e", "LANGUAGES", [
            "Python 3", "TypeScript", "JavaScript (ES6+)", "C / C++", "Bash / POSIX", "SQL · DuckDB"
        ], "1.5s"),
        ("s3", 508, 62, 218, 224, "#58d5f5", "WEB · DATA · AI", [
            "React 18 · Next.js", "Vite · Tailwind CSS", "FastAPI · Flask", "Neon Postgres", "4D WebGL", "Ollama · Groq API"
        ], "3.0s"),
        ("s4", 742, 62, 218, 224, "#f2c94c", "SYSTEMS & LABS", [
            "Linux (Debian/Arch)", "Git · GitHub Actions", "Vercel", "Postman", "VS Code", "Local-First AI"
        ], "4.5s"),
    ]
    defs = "".join(panel_defs(s[0], s[5]) for s in slabs)
    parts = []
    for gid, x, y, sw, sh, acc, heading, items, beg in slabs:
        parts.append(extruded_panel(x, y, sw, sh, 10, acc, gid, 14, "7s", beg))
        parts.append(pulse_dot(x + 22, y + 26, 3.8, acc, "2.8s", beg))
        parts.append(txt(x + 34, y + 30, heading, font_family=MONO, font_size="10.5", font_weight="700", fill=acc, letter_spacing="0.08em"))
        parts.append(f'<line x1="{x + 18}" y1="{y + 44}" x2="{x + sw - 18}" y2="{y + 44}" stroke="#1f293a" stroke-width="1" />')
        for j, it in enumerate(items):
            parts.append(txt(x + 20, y + 72 + j * 24, it, font_family=MONO, font_size="12", fill="#e6edf3"))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="3D Extruded Tech Stack and Arsenal">
  <defs>
    <clipPath id="aClip"><rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" /></clipPath>
    <linearGradient id="aBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#070a12" />
      <stop offset="50%" stop-color="#0d1122" />
      <stop offset="100%" stop-color="#070a12" />
    </linearGradient>
    {defs}
  </defs>
  <g clip-path="url(#aClip)">
    <rect width="{w}" height="{h}" fill="url(#aBg)" />
    {grid}
    {txt(40, 38, "TECH STACK  ·  3D MONOLITH ARSENAL", font_family=MONO, font_size="11.5", font_weight="700", fill="#bc8cff", letter_spacing="0.12em")}
    {txt(w - 40, 38, "OFFENSIVE  ·  DEFENSIVE  ·  FULL-STACK", font_family=MONO, font_size="10.5", fill="#6e7c94", text_anchor="end", letter_spacing="0.06em")}
    {"".join(parts)}
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="#243044" stroke-width="1.4" />
</svg>
'''


def build_footer() -> str:
    w, h = 1000, 108
    grid = perspective_grid(0, 20, 108, 1000, cols=20, rows=4, color="#58d5f5", opacity=0.22)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Footer Horizon">
  <defs>
    <clipPath id="fClip"><rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="16" /></clipPath>
    <linearGradient id="fBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#070a12" />
      <stop offset="100%" stop-color="#0b1322" />
    </linearGradient>
    <linearGradient id="fLine" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#58d5f5" stop-opacity="0" />
      <stop offset="50%" stop-color="#a6e22e" stop-opacity="0.8" />
      <stop offset="100%" stop-color="#bc8cff" stop-opacity="0" />
    </linearGradient>
  </defs>
  <g clip-path="url(#fClip)">
    <rect width="{w}" height="{h}" fill="url(#fBg)" />
    <line x1="0" y1="20" x2="{w}" y2="20" stroke="url(#fLine)" stroke-width="1.6" />
    <circle cx="-20" cy="20" r="3" fill="#a6e22e">
      <animate attributeName="cx" values="-20;1020;-20" dur="7s" repeatCount="indefinite" />
    </circle>
    {grid}
    {txt(w / 2, 58, "BUILD   ·   ANALYZE   ·   INSPECT   ·   DEFEND", font_family=MONO, font_size="12.5", font_weight="700", fill="#e6edf3", text_anchor="middle", letter_spacing="0.18em")}
    {txt(w / 2, 82, "Rithish S P  (@Ritzz-09)  ·  Securing & building on the web", font_family=MONO, font_size="10.5", fill="#7d8ba3", text_anchor="middle")}
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="16" fill="none" stroke="#243044" stroke-width="1.2" />
</svg>
'''


def build_dossier() -> str:
    """3D glassmorphic terminal dossier with live status telemetry and oscilloscope bars."""
    w, h = 1000, 366
    grid = perspective_grid(0, 120, 366, 1000, cols=16, rows=5, color="#a6e22e", opacity=0.07)
    lines = [
        ("[+]", "OPERATOR", "Rithish S P  (@Ritzz-09)", "#ffffff"),
        ("[+]", "ACADEMICS", "B.E. CSE · Jerusalem College of Engineering", "#e6edf3"),
        ("[+]", "PODIUMS", "1st ISACA CTF '26 · 3rd CYBER-X HUNT · 3rd HackerRank", "#f2c94c"),
        ("[+]", "INTERNSHIPS", "ELEVATE (SDE) · EdVyro · Networkwalks · Thiranex", "#bc8cff"),
        ("[+]", "SPECIALTY", "Web Exploitation · Digital Forensics · Local AI", "#58d5f5"),
        ("[+]", "CTF TEAMS", "FLAGGERS UNITED · NU11 H0R1Z0N", "#a6e22e"),
        ("[+]", "LIVE APPS", "ECHO (Vercel) · Museum of Almost · Life-XP", "#a6e22e"),
    ]
    total_dur = "32s"
    cw = 7.45

    def row_x_steps(key: str, val: str) -> list[float]:
        # Pixel x-coordinates relative to x=0 matching txt(64, "[+]"), txt(96, key), txt(196, ":"), txt(212, val)
        xs = [64.0]
        xs.extend(64.0 + c * cw for c in range(1, 4))
        xs.extend(96.0 + c * cw for c in range(1, len(key) + 1))
        xs.append(196.0 + cw)
        xs.extend(212.0 + c * cw for c in range(1, len(val) + 1))
        return xs

    cmd0_text = "$ ./identity_dossier.sh --inspect --3d"
    cmd8_text = "$ awaiting_mission --ready"
    line_timings = [
        (100, 107, [64.0 + c * 7.65 for c in range(len(cmd0_text) + 1)], 0.010, 0.125),
        *[
            (130 + idx * 26, 137 + idx * 26, row_x_steps(row[1], row[2]), 0.145 + idx * 0.095, 0.232 + idx * 0.095)
            for idx, row in enumerate(lines)
        ],
        (310, 317, [64.0 + c * 7.45 for c in range(len(cmd8_text) + 1)], 0.815, 0.890),
    ]

    clip_defs = []
    cur_t, cur_x, cur_y = [0.0], [64.0], [107]
    for i, (y_top, y_cur, xs, t0, t1) in enumerate(line_timings):
        kt = [0.0]
        wv = [0.0]
        n_steps = len(xs) - 1
        for s_idx, x_pos in enumerate(xs):
            frac = t0 + (t1 - t0) * (s_idx / max(1, n_steps))
            kt.append(frac)
            # Open clip all the way across the terminal interior once the final char is typed
            wv.append((x_pos - 60.0 + 3.0) if s_idx < n_steps else 624.0)
            cur_t.append(frac)
            cur_x.append(x_pos + 2.0)
            cur_y.append(y_cur)
        kt.extend([0.960, 0.980, 1.0])
        wv.extend([624.0, 0.0, 0.0])
        kt_s = ";".join(f"{v:.4f}" for v in kt)
        wv_s = ";".join(f"{v:.1f}" for v in wv)
        clip_defs.append(
            f'<clipPath id="dline-{i}"><rect x="60" y="{y_top}" width="0" height="24">'
            f'<animate attributeName="width" calcMode="discrete" dur="{total_dur}" repeatCount="indefinite" '
            f'values="{wv_s}" keyTimes="{kt_s}" />'
            f'</rect></clipPath>'
        )
    cur_t.extend([0.960, 0.980, 1.0])
    cur_x.extend([cur_x[-1], 64.0, 64.0])
    cur_y.extend([cur_y[-1], 107, 107])
    ct_s = ";".join(f"{v:.4f}" for v in cur_t)
    cx_s = ";".join(f"{v:.1f}" for v in cur_x)
    cy_s = ";".join(f"{v}" for v in cur_y)

    rows_svg = []
    for i, (tag, key, val, vc) in enumerate(lines):
        y = 148 + i * 26
        rows_svg.append(
            f'<g clip-path="url(#dline-{i + 1})">'
            + txt(64, y, tag, font_family=MONO, font_size="12", font_weight="700", fill="#ff5c8a")
            + txt(96, y, f"{key:<11}", font_family=MONO, font_size="12", font_weight="700", fill="#6e7c94")
            + txt(196, y, ":", font_family=MONO, font_size="12", fill="#475569")
            + txt(212, y, val, font_family=MONO, font_size="12", fill=vc)
            + '</g>'
        )

    # Live animated spectrum equalizer on right panel
    eq_bars = []
    eq_colors = ["#58d5f5", "#a6e22e", "#bc8cff", "#f2c94c", "#ff5c8a", "#58d5f5", "#a6e22e", "#bc8cff"]
    for i, col in enumerate(eq_colors):
        bx = 738 + i * 24
        h1 = 18 + (i * 13) % 34
        h2 = 52 - (i * 9) % 28
        y_base = 278
        dur = f"{1.4 + (i % 4) * 0.35:.2f}s"
        eq_bars.append(
            f'<rect x="{bx}" y="{y_base - h1}" width="12" height="{h1}" rx="3" fill="{col}" fill-opacity="0.82">'
            f'<animate attributeName="height" values="{h1};{h2};{h1}" dur="{dur}" repeatCount="indefinite" />'
            f'<animate attributeName="y" values="{y_base - h1};{y_base - h2};{y_base - h1}" dur="{dur}" repeatCount="indefinite" />'
            f'</rect>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="3D Terminal Dossier">
  <defs>
    <clipPath id="dClip"><rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" /></clipPath>
    <linearGradient id="dBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#070a12" />
      <stop offset="50%" stop-color="#0a131a" />
      <stop offset="100%" stop-color="#070a12" />
    </linearGradient>
    {"".join(clip_defs)}
    {panel_defs("dos", "#a6e22e")}
    {panel_defs("hud", "#58d5f5")}
  </defs>
  <g clip-path="url(#dClip)">
    <rect width="{w}" height="{h}" fill="url(#dBg)" />
    {grid}
    {txt(40, 34, "TERMINAL DOSSIER  ·  LOOPING LIVE TYPING", font_family=MONO, font_size="11.5", font_weight="700", fill="#a6e22e", letter_spacing="0.12em")}
    {txt(w - 40, 34, "PID 1337  ·  SHELL: ZSH  ·  LOOP: 32S", font_family=MONO, font_size="10", fill="#6e7c94", text_anchor="end", letter_spacing="0.06em")}

    <!-- Left 3D Glass Terminal Window -->
    {extruded_panel(40, 52, 650, 290, 9, "#a6e22e", "dos", 14, "7.5s", "0s")}
    <line x1="41" y1="88" x2="689" y2="88" stroke="#1f293a" stroke-width="1" />
    <circle cx="62" cy="70" r="4.5" fill="#ff5c8a" />
    <circle cx="77" cy="70" r="4.5" fill="#f2c94c" />
    <circle cx="92" cy="70" r="4.5" fill="#a6e22e" />
    {txt(112, 74, "ritzz-09@sec-node: ~/dossier (zsh)", font_family=MONO, font_size="11", fill="#8b97ac")}
    {txt(670, 74, "AUTO-TYPE", font_family=MONO, font_size="9.5", fill="#a6e22e", text_anchor="end", letter_spacing="0.08em")}

    <g clip-path="url(#dline-0)">
      <text x="64" y="118" font-family="{MONO}" font-size="12.5" fill="#58d5f5">$ <tspan fill="#ffffff">./identity_dossier.sh --inspect --3d</tspan></text>
    </g>
    {"".join(rows_svg)}
    <g clip-path="url(#dline-8)">
      <text x="64" y="328" font-family="{MONO}" font-size="12" fill="#a6e22e">$ <tspan fill="#8b97ac">awaiting_mission --ready</tspan></text>
    </g>
    <rect x="64" y="107" width="7" height="13" rx="1" fill="#a6e22e">
      <animate attributeName="x" calcMode="discrete" values="{cx_s}" keyTimes="{ct_s}" dur="{total_dur}" repeatCount="indefinite" />
      <animate attributeName="y" calcMode="discrete" values="{cy_s}" keyTimes="{ct_s}" dur="{total_dur}" repeatCount="indefinite" />
      <animate attributeName="opacity" values="1;0;1" dur="0.7s" repeatCount="indefinite" />
    </rect>

    <!-- Right 3D Live Signal HUD Card -->
    {extruded_panel(710, 52, 250, 290, 9, "#58d5f5", "hud", 14, "7.5s", "2.5s")}
    {pulse_dot(732, 76, 3.8, "#58d5f5", "2.2s")}
    {txt(744, 80, "NODE TELEMETRY", font_family=MONO, font_size="10.5", font_weight="700", fill="#58d5f5", letter_spacing="0.08em")}
    <line x1="728" y1="96" x2="942" y2="96" stroke="#1f293a" stroke-width="1" />

    {txt(732, 122, "3× PODIUM WINS (2026)", font_family=MONO, font_size="11", font_weight="700", fill="#f2c94c")}
    {txt(732, 142, "4× INTERNSHIP TRACKS", font_family=MONO, font_size="11", font_weight="700", fill="#bc8cff")}
    {txt(732, 162, "8× SECURITY LAB REPOS", font_family=MONO, font_size="11", font_weight="700", fill="#ff5c8a")}
    {txt(732, 182, "23× PUBLIC REPOSITORIES", font_family=MONO, font_size="11", font_weight="700", fill="#a6e22e")}

    <line x1="728" y1="202" x2="942" y2="202" stroke="#1f293a" stroke-width="1" />
    {txt(732, 218, "LIVE SIGNAL BUS", font_family=MONO, font_size="9.5", font_weight="700", fill="#6e7c94", letter_spacing="0.08em")}
    {"".join(eq_bars)}
    <line x1="732" y1="282" x2="938" y2="282" stroke="#243044" stroke-width="1" />
    {txt(732, 310, "STATUS: ONLINE · VERIFIED", font_family=MONO, font_size="10.5", fill="#a6e22e")}
    {txt(732, 326, "TZ: IST (+05:30) · INDIA", font_family=MONO, font_size="10", fill="#7d8ba3")}
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="#243044" stroke-width="1.4" />
</svg>
'''


def build_telemetry() -> str:
    """4 animated 3D radial ring gauges displaying verified real profile milestones."""
    w, h = 1000, 232
    grid = perspective_grid(0, 74, 232, 1000, cols=16, rows=4, color="#a6e22e", opacity=0.08)
    gauges = [
        ("g1", 40, "#f2c94c", "3×", "PODIUM FINISHES", "ISACA · CyberX · HackerRank", 210, "0s"),
        ("g2", 274, "#bc8cff", "4×", "INTERNSHIPS", "ELEVATE · EdVyro · NW · Thiranex", 224, "0.6s"),
        ("g3", 508, "#ff5c8a", "8×", "SECURITY LABS", "Recon · Sniffer · Cracker · CTF", 236, "1.2s"),
        ("g4", 742, "#58d5f5", "23", "PUBLIC REPOS", "Live Apps · AI · Toolkits", 252, "1.8s"),
    ]
    defs = "".join(panel_defs(g[0], g[2]) for g in gauges)
    parts = []
    r = 38
    circ = 2 * 3.14159 * r
    for gid, x, acc, big, label, sub, dash, beg in gauges:
        cx, cy = x + 109, 120
        parts.append(extruded_panel(x, 60, 218, 152, 8, acc, gid, 14, "7.5s", beg))
        parts.append(f'<circle cx="{cx}" cy="{cy - 10}" r="{r}" fill="none" stroke="#1b2436" stroke-width="6" />')
        parts.append(
            f'<circle cx="{cx}" cy="{cy - 10}" r="{r}" fill="none" stroke="{acc}" stroke-width="6" stroke-linecap="round" '
            f'stroke-dasharray="{dash} {circ:.1f}" transform="rotate(-90 {cx} {cy - 10})">'
            f'<animate attributeName="stroke-dasharray" values="0 {circ:.1f};{dash} {circ:.1f}" dur="1.8s" begin="{beg}" fill="freeze" />'
            f'<animate attributeName="stroke-opacity" values="0.75;1;0.75" dur="3.5s" begin="{beg}" repeatCount="indefinite" /></circle>'
        )
        parts.append(txt(cx, cy - 3, big, font_family=MONO, font_size="22", font_weight="800", fill="#ffffff", text_anchor="middle"))
        parts.append(txt(cx, cy + 48, label, font_family=MONO, font_size="10.5", font_weight="700", fill=acc, text_anchor="middle", letter_spacing="0.08em"))
        parts.append(txt(cx, cy + 66, sub, font_size="10.2", fill="#8b97ac", text_anchor="middle"))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Verified Engineering and Security Milestones HUD">
  <defs>
    <clipPath id="tmClip"><rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" /></clipPath>
    <linearGradient id="tmBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#070a12" />
      <stop offset="50%" stop-color="#0c1320" />
      <stop offset="100%" stop-color="#070a12" />
    </linearGradient>
    {defs}
  </defs>
  <g clip-path="url(#tmClip)">
    <rect width="{w}" height="{h}" fill="url(#tmBg)" />
    {grid}
    {txt(40, 38, "METRICS HUD  ·  VERIFIED MILESTONES", font_family=MONO, font_size="11.5", font_weight="700", fill="#a6e22e", letter_spacing="0.12em")}
    {txt(w - 40, 38, "LIVE ANIMATED RADIAL GAUGES", font_family=MONO, font_size="10", fill="#6e7c94", text_anchor="end", letter_spacing="0.06em")}
    {"".join(parts)}
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="#243044" stroke-width="1.4" />
</svg>
'''


def main() -> None:
    img_data = extract_banner_jpeg()
    ASSETS.mkdir(parents=True, exist_ok=True)
    (ASSETS / "hero-3d.svg").write_text(build_hero(img_data), encoding="utf-8")
    (ASSETS / "dossier-3d.svg").write_text(build_dossier(), encoding="utf-8")
    (ASSETS / "honors-3d.svg").write_text(build_honors(), encoding="utf-8")
    (ASSETS / "experience-3d.svg").write_text(build_experience(), encoding="utf-8")
    (ASSETS / "projects-3d.svg").write_text(build_projects(), encoding="utf-8")
    (ASSETS / "more-builds-3d.svg").write_text(build_more_builds(), encoding="utf-8")
    (ASSETS / "labs-3d.svg").write_text(build_labs(), encoding="utf-8")
    for fname, svg_text in build_split_decks().items():
        (ASSETS / fname).write_text(svg_text, encoding="utf-8")
    (ASSETS / "pipeline-3d.svg").write_text(build_pipeline(), encoding="utf-8")
    (ASSETS / "arsenal-3d.svg").write_text(build_security_arsenal(), encoding="utf-8")
    (ASSETS / "telemetry-3d.svg").write_text(build_telemetry(), encoding="utf-8")
    (ASSETS / "footer-3d.svg").write_text(build_footer(), encoding="utf-8")
    print("Generated 11 animated 3D SVGs in", ASSETS)


if __name__ == "__main__":
    main()
