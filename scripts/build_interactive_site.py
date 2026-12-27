#!/usr/bin/env python3
"""Generate interactive 3D cursor-reactive web experience (index.html) and README portal banner (assets/launch-3d.svg)."""

from pathlib import Path

from build_3d_svgs import MONO, extract_banner_jpeg, panel_defs, perspective_grid, pulse_dot, txt

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"


def build_launch_banner() -> str:
    """Sleek 3D launch portal SVG for README linking to the full cursor-reactive web experience."""
    w, h = 1000, 114
    grid = perspective_grid(0, 36, h, w, cols=18, rows=4, color="#58d5f5", opacity=0.14)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Launch Interactive 3D Cursor-Reactive Portfolio Experience">
  <defs>
    <clipPath id="lnClip"><rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="16" /></clipPath>
    <linearGradient id="lnBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0b1326" />
      <stop offset="50%" stop-color="#111936" />
      <stop offset="100%" stop-color="#0a1020" />
    </linearGradient>
    <linearGradient id="lnBeam" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0" />
      <stop offset="50%" stop-color="#58d5f5" stop-opacity="0.22" />
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0" />
    </linearGradient>
    {panel_defs("lnBtn", "#a6e22e", "#12241c", "#0a1612")}
  </defs>
  <g clip-path="url(#lnClip)">
    <rect width="{w}" height="{h}" fill="url(#lnBg)" />
    {grid}
    <rect x="-180" y="0" width="160" height="{h}" fill="url(#lnBeam)">
      <animate attributeName="x" values="-180;1060;1060" keyTimes="0;0.45;1" dur="5.2s" repeatCount="indefinite" />
    </rect>
    <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="16" fill="none" stroke="#58d5f5" stroke-opacity="0.75" stroke-width="1.6" stroke-dasharray="56 2200">
      <animate attributeName="stroke-dashoffset" values="2256;0" dur="6s" repeatCount="indefinite" />
    </rect>

    <!-- Animated cursor pointer reticle icon on left -->
    <circle cx="54" cy="57" r="22" fill="#58d5f5" fill-opacity="0.12" stroke="#58d5f5" stroke-opacity="0.55" stroke-width="1.2">
      <animate attributeName="r" values="18;26;18" dur="2.6s" repeatCount="indefinite" />
      <animate attributeName="stroke-opacity" values="0.7;0.15;0.7" dur="2.6s" repeatCount="indefinite" />
    </circle>
    <polygon points="48,45 48,69 54,63 59,72 62,70 57,61 65,61" fill="#ffffff" stroke="#070b14" stroke-width="1.2">
      <animate attributeName="opacity" values="0.85;1;0.85" dur="1.8s" repeatCount="indefinite" />
    </polygon>

    {pulse_dot(94, 38, 3.8, "#a6e22e", "1.8s")}
    {txt(110, 42, "TRUE CURSOR-REACTIVE 3D WEB EXPERIENCE", font_family=MONO, font_size="12", font_weight="700", fill="#a6e22e", letter_spacing="0.1em")}
    {txt(94, 66, "Interactive 3D Card Tilt · Cursor Spotlight · Morphing 3D Canvas · Typeable Live Terminal", font_size="14.5", font_weight="600", fill="#f1f5f9")}
    {txt(94, 86, "GitHub README sandboxes pointer hover on SVGs — click here to launch the full live 3D app", font_family=MONO, font_size="10", fill="#8b97ac")}

    <!-- Right CTA pill -->
    <rect x="742" y="34" width="222" height="46" rx="23" fill="url(#face-lnBtn)" stroke="#a6e22e" stroke-opacity="0.85" stroke-width="1.4" />
    {txt(853, 62, "ENTER 3D PORTAL ↗", font_family=MONO, font_size="12.5", font_weight="800", fill="#a6e22e", text_anchor="middle", letter_spacing="0.08em")}
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="16" fill="none" stroke="#2c3c58" stroke-width="1.4" />
</svg>
'''


def build_index_html() -> str:
    """Build self-contained 60fps cursor-reactive 3D portfolio app with WebGL-style canvas, mode toggles & live terminal."""
    portrait_uri = extract_banner_jpeg()
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Rithish S P (@Ritzz-09) · Interactive 3D Cyber &amp; Dev Portfolio</title>
  <meta name="description" content="Rithish S P (@Ritzz-09) — Cybersecurity Analyst &amp; Software Developer. Interactive 3D WebGL portfolio featuring 3x CTF podiums, 4 internships, and 23 repositories." />
  <meta name="theme-color" content="#050811" />
  <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='%23050811'/%3E%3Crect x='2' y='2' width='60' height='60' rx='14' fill='none' stroke='%2358d5f5' stroke-width='3'/%3E%3Ctext x='32' y='41' font-family='monospace' font-size='24' font-weight='800' fill='%23a6e22e' text-anchor='middle'%3ER09%3C/text%3E%3C/svg%3E" />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="https://ritzz-09.github.io/Ritzz-09/" />
  <meta property="og:title" content="Rithish S P (@Ritzz-09) · Interactive 3D Cyber &amp; Dev Portfolio" />
  <meta property="og:description" content="Cursor-reactive 3D portfolio · 1st Place ISACA CTF 2026 · 4 Internships · Full-Stack, 3D WebGL &amp; Local AI builds." />
  <meta property="og:image" content="https://raw.githubusercontent.com/Ritzz-09/Ritzz-09/main/assets/og-preview.png" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="Rithish S P (@Ritzz-09) · Interactive 3D Cyber &amp; Dev Portfolio" />
  <meta name="twitter:description" content="Cursor-reactive 3D portfolio · Cybersecurity &amp; Software Engineering" />
  <meta name="twitter:image" content="https://raw.githubusercontent.com/Ritzz-09/Ritzz-09/main/assets/og-preview.png" />
  <style>
    :root {{
      --bg: #050811;
      --bg-card: rgba(13, 19, 34, 0.72);
      --border: rgba(88, 213, 245, 0.22);
      --text: #eef4ff;
      --muted: #8b9ab5;
      --accent: #58d5f5;
      --sec: #ff5c8a;
      --lime: #a6e22e;
      --gold: #f2c94c;
      --purple: #bc8cff;
      --mono: 'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
      --sans: -apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Roboto, sans-serif;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html {{ scroll-behavior: smooth; background: var(--bg); color: var(--text); font-family: var(--sans); }}
    body {{
      min-height: 100vh;
      overflow-x: hidden;
      background:
        radial-gradient(circle at 15% 10%, rgba(88, 213, 245, 0.12), transparent 40%),
        radial-gradient(circle at 85% 20%, rgba(188, 140, 255, 0.11), transparent 42%),
        radial-gradient(circle at 50% 85%, rgba(166, 226, 46, 0.08), transparent 45%),
        var(--bg);
    }}
    body[data-mode="sec"] {{
      --accent: #ff5c8a;
      --border: rgba(255, 92, 138, 0.32);
    }}
    body[data-mode="dev"] {{
      --accent: #58d5f5;
      --border: rgba(88, 213, 245, 0.34);
    }}

    /* Ambient 3D Canvas & Cursor Follower */
    #spaceCanvas {{
      position: fixed;
      inset: 0;
      width: 100%;
      height: 100%;
      z-index: 0;
      pointer-events: none;
    }}
    .cursor-aura {{
      position: fixed;
      width: 340px;
      height: 340px;
      border-radius: 50%;
      pointer-events: none;
      z-index: 1;
      transform: translate(-50%, -50%);
      background: radial-gradient(circle, rgba(88, 213, 245, 0.14) 0%, rgba(188, 140, 255, 0.05) 45%, transparent 72%);
      transition: background 0.35s ease;
    }}
    body[data-mode="sec"] .cursor-aura {{
      background: radial-gradient(circle, rgba(255, 92, 138, 0.16) 0%, rgba(242, 201, 76, 0.05) 45%, transparent 72%);
    }}
    .cursor-ring {{
      position: fixed;
      width: 28px;
      height: 28px;
      border: 1.5px solid var(--accent);
      border-radius: 50%;
      pointer-events: none;
      z-index: 9999;
      transform: translate(-50%, -50%);
      transition: width 0.2s ease, height 0.2s ease, border-color 0.25s ease, background 0.2s ease;
      mix-blend-mode: screen;
    }}
    .cursor-ring.active {{
      width: 46px;
      height: 46px;
      background: rgba(88, 213, 245, 0.1);
    }}
    @media (hover: none), (pointer: coarse) {{
      .cursor-ring, .cursor-aura {{ display: none; }}
    }}

    /* Layout Container */
    .shell {{
      position: relative;
      z-index: 2;
      max-width: 1180px;
      margin: 0 auto;
      padding: 96px 22px 84px;
    }}

    /* Floating Interactive Top HUD Navbar */
    .hud-nav {{
      position: fixed;
      top: 14px;
      left: 50%;
      transform: translateX(-50%);
      width: min(1140px, calc(100% - 28px));
      z-index: 50;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      padding: 10px 18px;
      border-radius: 18px;
      background: rgba(7, 11, 20, 0.8);
      backdrop-filter: blur(18px);
      -webkit-backdrop-filter: blur(18px);
      border: 1px solid var(--border);
      box-shadow: 0 14px 40px rgba(0, 0, 0, 0.55);
      flex-wrap: wrap;
    }}
    .brand {{
      display: flex;
      align-items: center;
      gap: 10px;
      font-family: var(--mono);
      font-weight: 800;
      font-size: 14px;
      letter-spacing: 0.1em;
      color: #fff;
      text-decoration: none;
    }}
    .pulse-orb {{
      width: 9px;
      height: 9px;
      border-radius: 50%;
      background: var(--lime);
      box-shadow: 0 0 12px var(--lime);
      animation: orbPulse 2s infinite;
    }}
    @keyframes orbPulse {{
      0%, 100% {{ transform: scale(1); opacity: 1; }}
      50% {{ transform: scale(1.45); opacity: 0.55; }}
    }}

    .mode-switch {{
      display: inline-flex;
      background: rgba(15, 23, 42, 0.9);
      border: 1px solid rgba(148, 163, 184, 0.22);
      border-radius: 999px;
      padding: 4px;
      gap: 4px;
    }}
    .mode-btn {{
      border: none;
      background: transparent;
      color: var(--muted);
      font-family: var(--mono);
      font-size: 11px;
      font-weight: 700;
      padding: 7px 14px;
      border-radius: 999px;
      cursor: pointer;
      transition: all 0.22s ease;
      letter-spacing: 0.06em;
    }}
    .mode-btn:hover {{ color: #fff; }}
    .mode-btn.active[data-set="all"] {{ background: var(--lime); color: #071109; box-shadow: 0 0 18px rgba(166, 226, 46, 0.45); }}
    .mode-btn.active[data-set="sec"] {{ background: var(--sec); color: #fff; box-shadow: 0 0 18px rgba(255, 92, 138, 0.45); }}
    .mode-btn.active[data-set="dev"] {{ background: #58d5f5; color: #04131c; box-shadow: 0 0 18px rgba(88, 213, 245, 0.45); }}

    .nav-actions {{
      display: flex;
      align-items: center;
      gap: 8px;
    }}
    .pill-btn {{
      font-family: var(--mono);
      font-size: 11px;
      font-weight: 700;
      padding: 7px 12px;
      border-radius: 10px;
      border: 1px solid rgba(148, 163, 184, 0.24);
      background: rgba(15, 23, 42, 0.65);
      color: var(--text);
      cursor: pointer;
      text-decoration: none;
      transition: transform 0.18s ease, border-color 0.2s ease, box-shadow 0.2s ease;
    }}
    .pill-btn:hover {{
      transform: translateY(-2px);
      border-color: var(--accent);
      box-shadow: 0 0 16px rgba(88, 213, 245, 0.25);
    }}

    /* 3D Perspective Tilt Cards */
    .tilt-card {{
      position: relative;
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 18px;
      padding: 22px;
      backdrop-filter: blur(14px);
      -webkit-backdrop-filter: blur(14px);
      transform-style: preserve-3d;
      transition: transform 0.16s ease-out, border-color 0.25s ease, box-shadow 0.25s ease;
      overflow: hidden;
      --mx: 50%;
      --my: 50%;
    }}
    .tilt-card::before {{
      content: "";
      position: absolute;
      inset: 0;
      border-radius: inherit;
      background: radial-gradient(320px circle at var(--mx) var(--my), rgba(88, 213, 245, 0.18), transparent 65%);
      opacity: 0;
      transition: opacity 0.25s ease;
      pointer-events: none;
    }}
    .tilt-card:hover::before {{ opacity: 1; }}
    .tilt-card:hover {{
      border-color: var(--accent);
      box-shadow: 0 22px 50px rgba(0, 0, 0, 0.55), 0 0 28px rgba(88, 213, 245, 0.15);
    }}
    .tilt-card[data-accent="sec"]::before {{
      background: radial-gradient(320px circle at var(--mx) var(--my), rgba(255, 92, 138, 0.22), transparent 65%);
    }}
    .tilt-card[data-accent="sec"]:hover {{ border-color: var(--sec); box-shadow: 0 22px 50px rgba(0, 0, 0, 0.55), 0 0 28px rgba(255, 92, 138, 0.18); }}
    .tilt-card[data-accent="gold"]::before {{
      background: radial-gradient(320px circle at var(--mx) var(--my), rgba(242, 201, 76, 0.22), transparent 65%);
    }}
    .tilt-card[data-accent="gold"]:hover {{ border-color: var(--gold); }}
    .tilt-card[data-accent="lime"]::before {{
      background: radial-gradient(320px circle at var(--mx) var(--my), rgba(166, 226, 46, 0.2), transparent 65%);
    }}
    .tilt-card[data-accent="lime"]:hover {{ border-color: var(--lime); }}
    .tilt-card[data-accent="purple"]::before {{
      background: radial-gradient(320px circle at var(--mx) var(--my), rgba(188, 140, 255, 0.22), transparent 65%);
    }}
    .tilt-card[data-accent="purple"]:hover {{ border-color: var(--purple); }}

    .z-pop {{ transform: translateZ(22px); }}

    /* Hero Grid */
    .hero {{
      display: grid;
      grid-template-columns: 1.25fr 0.95fr;
      gap: 28px;
      align-items: center;
      margin-bottom: 34px;
    }}
    @media (max-width: 900px) {{
      .hero {{ grid-template-columns: 1fr; }}
    }}
    .badge-chip {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      font-family: var(--mono);
      font-size: 11px;
      font-weight: 700;
      color: var(--lime);
      background: rgba(19, 34, 24, 0.85);
      border: 1px solid rgba(166, 226, 46, 0.45);
      padding: 6px 14px;
      border-radius: 999px;
      margin-bottom: 16px;
      letter-spacing: 0.06em;
    }}
    h1.hero-name {{
      font-size: clamp(2.6rem, 5vw, 4.4rem);
      font-weight: 900;
      line-height: 1.04;
      letter-spacing: -0.03em;
      background: linear-gradient(92deg, #ffffff 0%, #d8efff 62%, #58d5f5 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      text-shadow: 0 12px 35px rgba(88, 213, 245, 0.16);
      margin-bottom: 12px;
    }}
    .dual-sub {{
      font-family: var(--mono);
      font-size: 13px;
      font-weight: 700;
      letter-spacing: 0.08em;
      margin-bottom: 14px;
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      align-items: center;
    }}
    .dual-sub .s {{ color: var(--sec); }}
    .dual-sub .d {{ color: #58d5f5; }}
    .hero-desc {{ color: #bcc8dc; font-size: 16px; line-height: 1.6; max-width: 56ch; margin-bottom: 8px; }}
    .hero-edu {{ color: var(--muted); font-size: 13.5px; margin-bottom: 22px; }}

    .stat-row {{
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 10px;
      margin-bottom: 22px;
    }}
    @media (max-width: 640px) {{ .stat-row {{ grid-template-columns: repeat(2, 1fr); }} }}
    .stat-mini {{
      padding: 12px 14px;
      border-radius: 13px;
      background: rgba(10, 16, 28, 0.85);
      border: 1px solid rgba(148, 163, 184, 0.2);
      transition: transform 0.2s ease, border-color 0.2s ease;
    }}
    .stat-mini:hover {{ transform: translateY(-4px); border-color: var(--accent); }}
    .stat-mini .val {{ font-family: var(--mono); font-size: 19px; font-weight: 800; color: #fff; }}
    .stat-mini .lbl {{ font-family: var(--mono); font-size: 10px; color: var(--muted); margin-top: 2px; }}

    .portrait-card {{
      padding: 14px;
      border-radius: 22px;
    }}
    .portrait-wrap {{
      position: relative;
      border-radius: 16px;
      overflow: hidden;
      border: 1px solid rgba(88, 213, 245, 0.45);
      aspect-ratio: 4 / 3;
    }}
    .portrait-wrap img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center;
      display: block;
      transition: transform 0.35s ease;
    }}
    .portrait-card:hover .portrait-wrap img {{ transform: scale(1.05); }}
    .portrait-overlay {{
      position: absolute;
      inset: 0;
      background: linear-gradient(180deg, transparent 50%, rgba(5, 8, 17, 0.9) 100%);
      display: flex;
      flex-direction: column;
      justify-content: flex-end;
      padding: 16px;
    }}
    .portrait-handle {{ font-family: var(--mono); font-size: 13px; font-weight: 800; color: #fff; }}
    .portrait-node {{ font-family: var(--mono); font-size: 11px; color: var(--lime); margin-top: 3px; }}

    /* Interactive Terminal */
    .terminal-card {{
      margin-bottom: 38px;
      padding: 0;
    }}
    .term-head {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 12px 18px;
      border-bottom: 1px solid rgba(148, 163, 184, 0.16);
      background: rgba(8, 12, 22, 0.9);
      flex-wrap: wrap;
      gap: 10px;
    }}
    .term-dots {{ display: flex; align-items: center; gap: 7px; }}
    .dot {{ width: 10px; height: 10px; border-radius: 50%; }}
    .term-title {{ font-family: var(--mono); font-size: 11.5px; color: var(--muted); margin-left: 8px; }}
    .term-presets {{ display: flex; flex-wrap: wrap; gap: 6px; }}
    .preset-btn {{
      font-family: var(--mono);
      font-size: 10.5px;
      padding: 4px 10px;
      border-radius: 7px;
      border: 1px solid rgba(166, 226, 46, 0.35);
      background: rgba(19, 34, 24, 0.65);
      color: var(--lime);
      cursor: pointer;
      transition: all 0.16s ease;
    }}
    .preset-btn:hover {{ background: var(--lime); color: #061008; transform: translateY(-1px); }}
    .term-body {{
      padding: 18px 20px;
      font-family: var(--mono);
      font-size: 12.5px;
      line-height: 1.65;
      min-height: 210px;
      max-height: 310px;
      overflow-y: auto;
    }}
    .term-line {{ margin-bottom: 4px; word-break: break-word; }}
    .term-tag {{ color: var(--sec); font-weight: 700; margin-right: 8px; }}
    .term-key {{ color: #7e8ea8; display: inline-block; min-width: 112px; font-weight: 700; }}
    .term-input-row {{
      display: flex;
      align-items: center;
      gap: 8px;
      padding: 10px 20px 16px;
      border-top: 1px dashed rgba(148, 163, 184, 0.14);
      font-family: var(--mono);
      font-size: 12.5px;
    }}
    .term-input {{
      flex: 1;
      background: transparent;
      border: none;
      outline: none;
      color: #fff;
      font-family: var(--mono);
      font-size: 12.5px;
      caret-color: var(--lime);
    }}

    /* Section Headings */
    .sec-head {{
      display: flex;
      align-items: flex-end;
      justify-content: space-between;
      margin: 44px 0 18px;
      gap: 12px;
      flex-wrap: wrap;
    }}
    .sec-kicker {{
      font-family: var(--mono);
      font-size: 11px;
      font-weight: 700;
      letter-spacing: 0.12em;
      color: var(--accent);
      margin-bottom: 4px;
    }}
    .sec-title {{ font-size: 24px; font-weight: 800; color: #fff; letter-spacing: -0.02em; }}
    .sec-sub {{ font-family: var(--mono); font-size: 11px; color: var(--muted); }}

    .grid-3 {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; }}
    .grid-4 {{ display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 15px; }}
    .grid-2 {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; }}
    @media (max-width: 960px) {{ .grid-4 {{ grid-template-columns: repeat(2, 1fr); }} .grid-3 {{ grid-template-columns: repeat(2, 1fr); }} }}
    @media (max-width: 620px) {{ .grid-4, .grid-3, .grid-2 {{ grid-template-columns: 1fr; }} }}

    .card-top {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 10px;
      font-family: var(--mono);
      font-size: 10px;
      font-weight: 700;
      letter-spacing: 0.06em;
    }}
    .card-title {{ font-size: 17px; font-weight: 800; color: #fff; margin-bottom: 6px; }}
    .card-body {{ font-size: 13px; color: #9fb0c7; line-height: 1.5; margin-bottom: 14px; }}
    .card-tags {{ display: flex; flex-wrap: wrap; gap: 6px; }}
    .tag-pill {{
      font-family: var(--mono);
      font-size: 10px;
      padding: 4px 9px;
      border-radius: 7px;
      background: rgba(255, 255, 255, 0.05);
      border: 1px solid rgba(255, 255, 255, 0.1);
      color: #cbd5e1;
      text-decoration: none;
      transition: border-color 0.2s ease, transform 0.15s ease;
    }}
    a.tag-pill:hover {{ border-color: var(--accent); color: #fff; transform: translateY(-2px); }}

    .lang-card {{ margin-bottom: 36px; }}
    .lang-head {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      flex-wrap: wrap;
      margin-bottom: 16px;
    }}
    .lang-grid {{
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 12px 24px;
    }}
    @media (max-width: 720px) {{ .lang-grid {{ grid-template-columns: 1fr; }} }}
    .lang-row {{ display: flex; flex-direction: column; gap: 6px; }}
    .lang-meta {{
      display: flex;
      justify-content: space-between;
      font-family: var(--mono);
      font-size: 11.5px;
      font-weight: 700;
    }}
    .lang-track {{
      width: 100%;
      height: 10px;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.06);
      overflow: hidden;
    }}
    .lang-fill {{
      height: 100%;
      border-radius: 999px;
      transition: width 0.7s cubic-bezier(0.22, 1, 0.36, 1);
    }}
    .lang-extras {{ margin-top: 14px; display: flex; flex-wrap: wrap; gap: 7px; }}

    .hidden-by-filter {{ display: none !important; }}
    footer {{
      margin-top: 64px;
      padding: 24px;
      text-align: center;
      border-top: 1px solid rgba(148, 163, 184, 0.15);
      font-family: var(--mono);
      font-size: 11.5px;
      color: var(--muted);
    }}
  </style>
</head>
<body data-mode="all">
  <canvas id="spaceCanvas"></canvas>
  <div class="cursor-aura" id="cursorAura"></div>
  <div class="cursor-ring" id="cursorRing"></div>

  <nav class="hud-nav">
    <a href="#" class="brand"><span class="pulse-orb"></span>RITZZ-09</a>
    <div class="mode-switch" role="group" aria-label="Filter Identity Mode">
      <button class="mode-btn active" data-set="all">ALL SYSTEMS</button>
      <button class="mode-btn" data-set="sec">SEC::OPS</button>
      <button class="mode-btn" data-set="dev">DEV::BUILD</button>
    </div>
    <div class="nav-actions">
      <button class="pill-btn" id="fxToggle">3D FX: ON</button>
      <a class="pill-btn" href="https://github.com/Ritzz-09/Ritzz-09">README ↗</a>
      <a class="pill-btn" href="https://www.linkedin.com/in/rithish-s-p/">LINKEDIN ↗</a>
    </div>
  </nav>

  <main class="shell">
    <section class="hero">
      <div>
        <div class="badge-chip"><span class="pulse-orb"></span> 1ST PLACE · ISACA CTF 2026</div>
        <h1 class="hero-name">Rithish S P</h1>
        <div class="dual-sub">
          <span class="s">CYBERSECURITY ANALYST</span>
          <span style="color:#64748b">//</span>
          <span class="d">SOFTWARE DEVELOPER</span>
        </div>
        <p class="hero-desc">
          Building resilient full-stack cloud systems, 3D WebGL visualizations, and local-first AI tools — backed by competitive CTF forensics &amp; offensive security engineering.
        </p>
        <p class="hero-edu">B.E. Computer Science &amp; Engineering · Jerusalem College of Engineering, India</p>

        <div class="stat-row">
          <div class="stat-mini"><div class="val" id="liveRepos">23</div><div class="lbl">PUBLIC REPOS</div></div>
          <div class="stat-mini"><div class="val" id="liveFollowers">66</div><div class="lbl">FOLLOWERS</div></div>
          <div class="stat-mini"><div class="val" style="color:var(--gold)">3×</div><div class="lbl">PODIUM WINS</div></div>
          <div class="stat-mini"><div class="val" style="color:var(--purple)">4×</div><div class="lbl">INTERNSHIPS</div></div>
        </div>

        <div class="card-tags">
          <a class="tag-pill" href="#terminal">&gt;_ Interactive Terminal</a>
          <a class="tag-pill" href="#honors">3× Verified Certificates</a>
          <a class="tag-pill" href="https://echo-platform-seven.vercel.app">ECHO Live ↗</a>
          <a class="tag-pill" href="https://museum-of-almost-gallery.embarko.app">Museum of Almost 3D ↗</a>
          <a class="tag-pill" href="https://life-xp-bice.vercel.app">Life-XP Live ↗</a>
        </div>
      </div>

      <div class="tilt-card portrait-card" data-tilt="12" data-accent="accent">
        <div class="portrait-wrap z-pop">
          <img src="{portrait_uri}" alt="Rithish S P" />
          <div class="portrait-overlay">
            <div class="portrait-handle">@Ritzz-09 · Interactive 3D Viewport</div>
            <div class="portrait-node" id="liveSyncTxt">sec-node · india · move cursor to tilt &amp; steer 3D space</div>
          </div>
        </div>
      </div>
    </section>

    <!-- Interactive Typeable Terminal -->
    <section id="terminal" class="tilt-card terminal-card" data-tilt="4" data-accent="lime">
      <div class="term-head">
        <div class="term-dots">
          <span class="dot" style="background:#ff5c8a"></span>
          <span class="dot" style="background:#f2c94c"></span>
          <span class="dot" style="background:#a6e22e"></span>
          <span class="term-title">ritzz-09@sec-node: ~/dossier (interactive zsh)</span>
        </div>
        <div class="term-presets">
          <button class="preset-btn" data-cmd="dossier">./identity_dossier.sh</button>
          <button class="preset-btn" data-cmd="honors">honors --podium</button>
          <button class="preset-btn" data-cmd="internships">internships --4</button>
          <button class="preset-btn" data-cmd="labs">labs --sec</button>
          <button class="preset-btn" data-cmd="projects">builds --3d</button>
          <button class="preset-btn" data-cmd="clear">clear</button>
        </div>
      </div>
      <div class="term-body" id="termBody"></div>
      <div class="term-input-row">
        <span style="color:var(--lime)">ritzz-09$</span>
        <input id="termInput" class="term-input" type="text" autocomplete="off" placeholder="type 'help', 'honors', 'labs', 'projects', 'internships', or 'clear'..." />
      </div>
    </section>

    <!-- Live Multi-Language Synthesizer Card (updates live from GitHub API for ALL languages) -->
    <section id="languages" class="tilt-card lang-card" data-tilt="4" data-accent="accent">
      <div class="z-pop">
        <div class="lang-head">
          <div>
            <div class="sec-kicker" style="color:#58d5f5">LIVE GITHUB TELEMETRY · MULTI-LANGUAGE INDEX</div>
            <h2 class="sec-title" style="font-size:20px;">Active Coding Stack (<span id="langTotalBadge">4 Languages</span>)</h2>
          </div>
          <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap;">
            <span id="langSyncStatus" class="sec-sub">Hydrating from api.github.com...</span>
            <button id="refreshLangBtn" class="pill-btn" type="button">SYNC LIVE ↻</button>
          </div>
        </div>
        <div id="langBars" class="lang-grid"></div>
        <div id="langExtras" class="lang-extras"></div>
      </div>
    </section>

    <!-- Honors Podium -->
    <section id="honors" data-track="sec">
      <div class="sec-head">
        <div>
          <div class="sec-kicker" style="color:var(--gold)">HONORS · VERIFIED 2026 PODIUMS</div>
          <h2 class="sec-title">Competition Podiums &amp; Certificates</h2>
        </div>
        <div class="sec-sub">Hover any card for 3D tilt · Click PDF badges to inspect</div>
      </div>
      <div class="grid-3">
        <div class="tilt-card" data-accent="gold" data-tilt="10">
          <div class="z-pop">
            <div class="card-top"><span style="color:var(--gold)">🏆 1ST PLACE</span><span style="color:var(--muted)">19 SEP 2026</span></div>
            <div class="card-title">ISACA CTF 2026</div>
            <div class="card-body">Secure AI Summit (ISACA Trivandrum Chapter · Lemon Tree Premier). Team <strong>FLAGGERS UNITED</strong>.</div>
            <div class="card-tags">
              <a class="tag-pill" href="./certs/isaca-ctf-2026.pdf">PDF Certificate ↗</a>
              <a class="tag-pill" href="https://www.linkedin.com/feed/update/urn:li:activity:7507331341433249792/">LinkedIn Post ↗</a>
            </div>
          </div>
        </div>
        <div class="tilt-card" data-accent="lime" data-tilt="10">
          <div class="z-pop">
            <div class="card-top"><span style="color:var(--lime)">🥉 3RD PRIZE</span><span style="color:var(--muted)">24 SEP 2026</span></div>
            <div class="card-title">CYBER-X HUNT</div>
            <div class="card-body">National Level CTF organized by Dept. of CSE (Cyber Security), DSCET Chennai.</div>
            <div class="card-tags">
              <a class="tag-pill" href="./certs/cyber-x-hunt-2026.pdf">PDF Certificate ↗</a>
            </div>
          </div>
        </div>
        <div class="tilt-card" data-accent="accent" data-tilt="10">
          <div class="z-pop">
            <div class="card-top"><span style="color:#58d5f5">🥉 3RD PLACE</span><span style="color:var(--muted)">17 MAY 2026</span></div>
            <div class="card-title">Competitive Programming</div>
            <div class="card-body">3rd Place podium finish in HackerRank Problem Solving &amp; Algorithmic Coding challenge.</div>
            <div class="card-tags">
              <a class="tag-pill" href="./certs/hackerrank-2026.pdf">PDF Certificate ↗</a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 4 Internships -->
    <section id="internships">
      <div class="sec-head">
        <div>
          <div class="sec-kicker" style="color:var(--purple)">EXPERIENCE · 4 VERIFIED INTERNSHIPS</div>
          <h2 class="sec-title">Software Development &amp; Security Tracks</h2>
        </div>
        <div class="sec-sub">1 SDE + 3 Cybersecurity Internships · All PDF certificates attached</div>
      </div>
      <div class="grid-4">
        <div class="tilt-card" data-track="dev" data-accent="purple" data-tilt="11">
          <div class="z-pop">
            <div class="card-top"><span style="color:var(--purple)">01 · SDE INTERN</span><span style="color:var(--muted)">DEC '26–JAN '27</span></div>
            <div class="card-title">ELEVATE</div>
            <div class="card-body">Engineered <strong>CredVault</strong> full-stack REST + SQLite app. Credential ID: <code>ELVT-CERT-J2H7U</code>.</div>
            <div class="card-tags">
              <a class="tag-pill" href="./certs/elevate-internship.pdf">PDF Cert ↗</a>
              <a class="tag-pill" href="https://github.com/Ritzz-09/ELEVATE-SDE-Task-4">CredVault Repo ↗</a>
            </div>
          </div>
        </div>
        <div class="tilt-card" data-track="sec" data-accent="lime" data-tilt="11">
          <div class="z-pop">
            <div class="card-top"><span style="color:var(--lime)">02 · CYBERSECURITY</span><span style="color:var(--muted)">OCT 2026</span></div>
            <div class="card-title">EdVyro</div>
            <div class="card-body">5-task virtual cybersec internship (STRIDE, risk modeling). ID: <code>EDV-OCT26TOOCT26-057</code>.</div>
            <div class="card-tags">
              <a class="tag-pill" href="./certs/edvyro-internship.pdf">PDF Cert ↗</a>
              <a class="tag-pill" href="https://edvyro.in/index.html?verify=EDV-OCT26TOOCT26-057">Verify ↗</a>
              <a class="tag-pill" href="https://github.com/Ritzz-09/EdVyro-Internship">Repo ↗</a>
            </div>
          </div>
        </div>
        <div class="tilt-card" data-track="sec" data-accent="accent" data-tilt="11">
          <div class="z-pop">
            <div class="card-top"><span style="color:#58d5f5">03 · CYBERSECURITY</span><span style="color:var(--muted)">20 DEC 2026</span></div>
            <div class="card-title">Networkwalks</div>
            <div class="card-body">Traffic analysis, network topology &amp; security ops modules. Cert No: <code>NW-83-L9M</code>.</div>
            <div class="card-tags">
              <a class="tag-pill" href="./certs/networkwalks-internship.pdf">PDF Cert ↗</a>
              <a class="tag-pill" href="https://github.com/Ritzz-09/Networkwalks-Internship">Repo ↗</a>
            </div>
          </div>
        </div>
        <div class="tilt-card" data-track="sec" data-accent="gold" data-tilt="11">
          <div class="z-pop">
            <div class="card-top"><span style="color:var(--gold)">04 · CYBERSECURITY</span><span style="color:var(--muted)">NOV–DEC 2026</span></div>
            <div class="card-title">Thiranex</div>
            <div class="card-body">Entropy + salted scrypt password security analyzer. ID: <code>THX-NOV2626-324</code>.</div>
            <div class="card-tags">
              <a class="tag-pill" href="./certs/thiranex-internship.pdf">PDF Cert ↗</a>
              <a class="tag-pill" href="https://github.com/Ritzz-09/Thiranex-internship">Repo ↗</a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Software & 3D WebGL Builds -->
    <section id="projects" data-track="dev">
      <div class="sec-head">
        <div>
          <div class="sec-kicker" style="color:#58d5f5">DEV::BUILD · 8 SIGNATURE SYSTEMS</div>
          <h2 class="sec-title">3D WebGL, Local AI &amp; Full-Stack Apps</h2>
        </div>
        <div class="sec-sub">Cursor-reactive glass cards · Direct GitHub &amp; live deploy links</div>
      </div>
      <div class="grid-4">
        <div class="tilt-card" data-accent="lime" data-tilt="10"><div class="z-pop">
          <div class="card-top"><span style="color:var(--lime)">LIVE VERCEL</span></div>
          <div class="card-title">ECHO</div>
          <div class="card-body">Graph-driven collaborative full-stack knowledge platform backed by Neon Postgres.</div>
          <div class="card-tags"><a class="tag-pill" href="https://github.com/Ritzz-09/ECHO">Code ↗</a><a class="tag-pill" href="https://echo-platform-seven.vercel.app">Live ↗</a></div>
        </div></div>
        <div class="tilt-card" data-accent="accent" data-tilt="10"><div class="z-pop">
          <div class="card-top"><span style="color:#58d5f5">LOCAL AI + RAG</span></div>
          <div class="card-title">Findra</div>
          <div class="card-body">Desktop &amp; web local-first AI search indexing with Ollama, FastAPI &amp; OCR.</div>
          <div class="card-tags"><a class="tag-pill" href="https://github.com/Ritzz-09/Findra">GitHub ↗</a></div>
        </div></div>
        <div class="tilt-card" data-accent="sec" data-tilt="10"><div class="z-pop">
          <div class="card-top"><span style="color:var(--sec)">4D WEBGL</span></div>
          <div class="card-title">FloatChat</div>
          <div class="card-body">Interactive 4D WebGL ocean telemetry globe powered by DuckDB analytical queries.</div>
          <div class="card-tags"><a class="tag-pill" href="https://github.com/Ritzz-09/Floatchat">GitHub ↗</a></div>
        </div></div>
        <div class="tilt-card" data-accent="purple" data-tilt="10"><div class="z-pop">
          <div class="card-top"><span style="color:var(--purple)">THREE.JS 3D</span></div>
          <div class="card-title">Museum of Almost</div>
          <div class="card-body">Walkable 3D gallery web showcase crafted with interactive lighting &amp; shaders.</div>
          <div class="card-tags"><a class="tag-pill" href="https://github.com/Ritzz-09/Museum-of-almost">Code ↗</a><a class="tag-pill" href="https://museum-of-almost-gallery.embarko.app">Visit 3D ↗</a></div>
        </div></div>
        <div class="tilt-card" data-accent="gold" data-tilt="10"><div class="z-pop">
          <div class="card-top"><span style="color:var(--gold)">SEC SCANNER</span></div>
          <div class="card-title">Slythexa</div>
          <div class="card-body">Automated reconnaissance &amp; security analysis toolkit in Python.</div>
          <div class="card-tags"><a class="tag-pill" href="https://github.com/Ritzz-09/Slythexa">GitHub ↗</a></div>
        </div></div>
        <div class="tilt-card" data-accent="accent" data-tilt="10"><div class="z-pop">
          <div class="card-top"><span style="color:#58d5f5">AI ASSISTANT</span></div>
          <div class="card-title">Aizen</div>
          <div class="card-body">Low-latency voice &amp; conversational AI interface built with Groq LPU workflows.</div>
          <div class="card-tags"><a class="tag-pill" href="https://github.com/Ritzz-09/Aizen">GitHub ↗</a></div>
        </div></div>
        <div class="tilt-card" data-accent="lime" data-tilt="10"><div class="z-pop">
          <div class="card-top"><span style="color:var(--lime)">LIVE NEXT.JS</span></div>
          <div class="card-title">Life-XP</div>
          <div class="card-body">RPG-inspired productivity &amp; habit leveling web application deployed on Vercel.</div>
          <div class="card-tags"><a class="tag-pill" href="https://github.com/Ritzz-09/Life-XP">Code ↗</a><a class="tag-pill" href="https://life-xp-bice.vercel.app">Live ↗</a></div>
        </div></div>
        <div class="tilt-card" data-accent="purple" data-tilt="10"><div class="z-pop">
          <div class="card-top"><span style="color:var(--purple)">FLASK AI</span></div>
          <div class="card-title">Codi Craft</div>
          <div class="card-body">AI code synthesis &amp; scaffolding workbench powered by Flask.</div>
          <div class="card-tags"><a class="tag-pill" href="https://github.com/Ritzz-09/codi-craft">GitHub ↗</a></div>
        </div></div>
      </div>
    </section>

    <!-- Offensive Security Labs -->
    <section id="labs" data-track="sec">
      <div class="sec-head">
        <div>
          <div class="sec-kicker" style="color:var(--sec)">SEC::OPS · 8 RED-TEAM &amp; CTF LABS</div>
          <h2 class="sec-title">Offensive Tooling, Forensics &amp; CTF Writeups</h2>
        </div>
        <div class="sec-sub">Toggle SEC::OPS above to isolate this track</div>
      </div>
      <div class="grid-4">
        <div class="tilt-card" data-accent="gold" data-tilt="10"><div class="z-pop"><div class="card-top"><span style="color:var(--gold)">CTF PLAYBOOK</span></div><div class="card-title">ctf-writeups</div><div class="card-body">Shaastra, ISACA &amp; Cyber-X exploitation walkthroughs.</div><div class="card-tags"><a class="tag-pill" href="https://github.com/Ritzz-09/ctf-writeups">Open Repo ↗</a></div></div></div>
        <div class="tilt-card" data-accent="accent" data-tilt="10"><div class="z-pop"><div class="card-top"><span style="color:#58d5f5">NET TRAFFIC</span></div><div class="card-title">Packet-sniffer</div><div class="card-body">Raw frame decoder &amp; PCAP header inspector.</div><div class="card-tags"><a class="tag-pill" href="https://github.com/Ritzz-09/Packet-sniffer">Open Repo ↗</a></div></div></div>
        <div class="tilt-card" data-accent="lime" data-tilt="10"><div class="z-pop"><div class="card-top"><span style="color:var(--lime)">RECON</span></div><div class="card-title">Port-scanner</div><div class="card-body">Multi-threaded TCP banner &amp; port enumerator.</div><div class="card-tags"><a class="tag-pill" href="https://github.com/Ritzz-09/Port-scanner">Open Repo ↗</a></div></div></div>
        <div class="tilt-card" data-accent="sec" data-tilt="10"><div class="z-pop"><div class="card-top"><span style="color:var(--sec)">AUDIT LAB</span></div><div class="card-title">Key-logger</div><div class="card-body">Controlled input hook analysis for endpoint defense.</div><div class="card-tags"><a class="tag-pill" href="https://github.com/Ritzz-09/Key-logger">Open Repo ↗</a></div></div></div>
        <div class="tilt-card" data-accent="sec" data-tilt="10"><div class="z-pop"><div class="card-top"><span style="color:var(--sec)">HASH AUDIT</span></div><div class="card-title">Password-cracker</div><div class="card-body">Dictionary &amp; digest benchmark utilities.</div><div class="card-tags"><a class="tag-pill" href="https://github.com/Ritzz-09/Password-cracker">Open Repo ↗</a></div></div></div>
        <div class="tilt-card" data-accent="purple" data-tilt="10"><div class="z-pop"><div class="card-top"><span style="color:var(--purple)">ENTROPY</span></div><div class="card-title">Password-analyzer</div><div class="card-body">Strength scoring, pattern checks &amp; policy audit.</div><div class="card-tags"><a class="tag-pill" href="https://github.com/Ritzz-09/Password-security-analyzer">Open Repo ↗</a></div></div></div>
        <div class="tilt-card" data-accent="accent" data-tilt="10"><div class="z-pop"><div class="card-top"><span style="color:#58d5f5">SOCKETS</span></div><div class="card-title">Reverse-shell</div><div class="card-body">Encrypted lab socket C2 study for red-team drills.</div><div class="card-tags"><a class="tag-pill" href="https://github.com/Ritzz-09/Reverse-shell">Open Repo ↗</a></div></div></div>
        <div class="tilt-card" data-accent="gold" data-tilt="10"><div class="z-pop"><div class="card-top"><span style="color:var(--gold)">SANDBOX SIM</span></div><div class="card-title">Malware-simulator</div><div class="card-body">Safe payload simulation for detection tuning.</div><div class="card-tags"><a class="tag-pill" href="https://github.com/Ritzz-09/Malware-simulator">Open Repo ↗</a></div></div></div>
      </div>
    </section>

    <footer>
      Rithish S P (@Ritzz-09) · Interactive 3D Canvas &amp; Perspective Tilt Engine · Built for cursor reactivity
    </footer>
  </main>

  <script>
    (() => {{
      // 1. Live GitHub REST Hydration (Profile Stats + All Languages Dynamically)
      const LANG_PALETTE = ["#a6e22e", "#f2c94c", "#58d5f5", "#bc8cff", "#ff5c8a", "#f5a623", "#38bdf8", "#c084fc"];
      const FALLBACK_LANGS = [["Python", 16], ["JavaScript", 3], ["TypeScript", 2], ["HTML", 1]];

      function renderLanguages(entries, sourceLabel) {{
        const total = Math.max(1, entries.reduce((acc, [, n]) => acc + n, 0));
        const topBars = entries.slice(0, 6);
        const overflow = entries.slice(6);
        document.getElementById("langTotalBadge").textContent =
          `${{entries.length}} Language${{entries.length === 1 ? "" : "s"}}`;
        document.getElementById("langSyncStatus").textContent = sourceLabel;

        const barsEl = document.getElementById("langBars");
        barsEl.innerHTML = topBars.map(([name, count], idx) => {{
          const pct = Math.max(1, Math.round((100 * count) / total));
          const col = LANG_PALETTE[idx % LANG_PALETTE.length];
          return `
            <div class="lang-row">
              <div class="lang-meta">
                <span>${{name}}</span>
                <span style="color:${{col}}">${{pct}}% · ${{count}} repo${{count === 1 ? "" : "s"}}</span>
              </div>
              <div class="lang-track">
                <div class="lang-fill" style="width:${{pct}}%;background:${{col}};box-shadow:0 0 12px ${{col}}55;"></div>
              </div>
            </div>`;
        }}).join("");

        const extrasEl = document.getElementById("langExtras");
        if (overflow.length) {{
          extrasEl.innerHTML = overflow.map(([name, count], i) => {{
            const col = LANG_PALETTE[(i + 6) % LANG_PALETTE.length];
            const pct = Math.max(1, Math.round((100 * count) / total));
            return `<span class="tag-pill" style="border-color:${{col}}66;color:${{col}}">${{name}} · ${{pct}}% (${{count}})</span>`;
          }}).join("");
        }} else {{
          extrasEl.innerHTML = `<span class="sec-sub">Automatically expands with bars + pills as you add Go, Rust, C++, Shell, Solidity, or any new language.</span>`;
        }}
      }}

      renderLanguages(FALLBACK_LANGS, "Baseline loaded · syncing...");

      async function syncLiveGitHub() {{
        const btn = document.getElementById("refreshLangBtn");
        if (btn) btn.textContent = "SYNCING...";
        try {{
          const [uRes, rRes] = await Promise.all([
            fetch("https://api.github.com/users/Ritzz-09"),
            fetch("https://api.github.com/users/Ritzz-09/repos?per_page=100&sort=pushed"),
          ]);
          if (uRes.ok) {{
            const u = await uRes.json();
            if (u.public_repos) document.getElementById("liveRepos").textContent = u.public_repos;
            if (u.followers) document.getElementById("liveFollowers").textContent = u.followers;
            document.getElementById("liveSyncTxt").textContent =
              `sec-node · live github sync · ${{u.public_repos}} repos · ${{u.followers}} followers`;
          }}
          if (rRes.ok) {{
            const repos = await rRes.json();
            const counts = {{}};
            repos.forEach(r => {{
              if (r.language) counts[r.language] = (counts[r.language] || 0) + 1;
            }});
            const sorted = Object.entries(counts).sort((a, b) => b[1] - a[1]);
            if (sorted.length) {{
              renderLanguages(sorted, `Live API · ${{repos.length}} repos · updated just now`);
            }}
          }}
        }} catch {{
          document.getElementById("langSyncStatus").textContent = "Cached baseline active";
        }} finally {{
          if (btn) btn.textContent = "SYNC LIVE ↻";
        }}
      }}

      document.getElementById("refreshLangBtn")?.addEventListener("click", syncLiveGitHub);
      syncLiveGitHub();

      // 2. Smooth Cursor Aura, Magnetic Ring & 3D Card Perspective Tilt
      const aura = document.getElementById("cursorAura");
      const ring = document.getElementById("cursorRing");
      let mx = window.innerWidth * 0.5, my = window.innerHeight * 0.4;
      let ax = mx, ay = my;
      let fxEnabled = !window.matchMedia("(prefers-reduced-motion: reduce)").matches;

      window.addEventListener("mousemove", e => {{
        mx = e.clientX;
        my = e.clientY;
        ring.style.left = mx + "px";
        ring.style.top = my + "px";
      }}, {{ passive: true }});

      document.querySelectorAll("a, button, input").forEach(el => {{
        el.addEventListener("mouseenter", () => ring.classList.add("active"));
        el.addEventListener("mouseleave", () => ring.classList.remove("active"));
      }});

      document.querySelectorAll(".tilt-card").forEach(card => {{
        const maxTilt = parseFloat(card.dataset.tilt || "8");
        card.addEventListener("mousemove", e => {{
          if (!fxEnabled) return;
          const r = card.getBoundingClientRect();
          const px = (e.clientX - r.left) / r.width;
          const py = (e.clientY - r.top) / r.height;
          const rx = (0.5 - py) * maxTilt;
          const ry = (px - 0.5) * maxTilt;
          card.style.setProperty("--mx", `${{(px * 100).toFixed(1)}}%`);
          card.style.setProperty("--my", `${{(py * 100).toFixed(1)}}%`);
          card.style.transform = `perspective(1050px) rotateX(${{rx.toFixed(2)}}deg) rotateY(${{ry.toFixed(2)}}deg) translateY(-4px)`;
        }});
        card.addEventListener("mouseleave", () => {{
          card.style.transform = "perspective(1050px) rotateX(0deg) rotateY(0deg) translateY(0px)";
        }});
      }});

      // 3. Mode Toggle Switcher (ALL / SEC / DEV)
      const modeBtns = document.querySelectorAll(".mode-btn");
      function setMode(m) {{
        document.body.dataset.mode = m;
        modeBtns.forEach(b => b.classList.toggle("active", b.dataset.set === m));
        document.querySelectorAll("[data-track]").forEach(el => {{
          const t = el.dataset.track;
          el.classList.toggle("hidden-by-filter", m !== "all" && t !== m);
        }});
      }}
      modeBtns.forEach(b => b.addEventListener("click", () => setMode(b.dataset.set)));

      const fxBtn = document.getElementById("fxToggle");
      fxBtn.addEventListener("click", () => {{
        fxEnabled = !fxEnabled;
        fxBtn.textContent = fxEnabled ? "3D FX: ON" : "3D FX: PAUSED";
      }});

      // 4. Live Interactive Typeable Terminal
      const termBody = document.getElementById("termBody");
      const termInput = document.getElementById("termInput");
      let typeTimer = null;

      function printRows(cmdLabel, rows) {{
        if (typeTimer) clearInterval(typeTimer);
        termBody.innerHTML = `<div class="term-line"><span style="color:#58d5f5">$</span> <span style="color:#fff">${{cmdLabel}}</span></div>`;
        let i = 0;
        typeTimer = setInterval(() => {{
          if (i >= rows.length) {{
            clearInterval(typeTimer);
            const done = document.createElement("div");
            done.className = "term-line";
            done.innerHTML = `<span style="color:var(--lime)">$ awaiting_input --ready</span>`;
            termBody.appendChild(done);
            termBody.scrollTop = termBody.scrollHeight;
            return;
          }}
          const [key, val, col] = rows[i++];
          const d = document.createElement("div");
          d.className = "term-line";
          d.innerHTML = `<span class="term-tag">[+]</span><span class="term-key">${{key}}</span> <span style="color:#475569">:</span> <span style="color:${{col || '#e2e8f0'}}">${{val}}</span>`;
          termBody.appendChild(d);
          termBody.scrollTop = termBody.scrollHeight;
        }}, 130);
      }}

      const COMMANDS = {{
        dossier: ["./identity_dossier.sh --inspect --interactive", [
          ["OPERATOR", "Rithish S P (@Ritzz-09)", "#ffffff"],
          ["ACADEMICS", "B.E. CSE · Jerusalem College of Engineering", "#e2e8f0"],
          ["PODIUMS", "1st ISACA CTF '26 · 3rd CYBER-X HUNT · 3rd HackerRank", "#f2c94c"],
          ["INTERNSHIPS", "ELEVATE (SDE) · EdVyro · Networkwalks · Thiranex", "#bc8cff"],
          ["SPECIALTY", "Web Exploitation · Digital Forensics · 3D Web · Local AI", "#58d5f5"],
          ["CTF TEAMS", "FLAGGERS UNITED · NU11 H0R1Z0N", "#a6e22e"],
          ["LIVE APPS", "ECHO (Vercel) · Museum of Almost · Life-XP", "#a6e22e"],
        ]],
        honors: ["honors --verified-2026", [
          ["1ST PLACE", "ISACA CTF 2026 · Secure AI Summit (Team FLAGGERS UNITED)", "#f2c94c"],
          ["3RD PRIZE", "CYBER-X HUNT · National Level CTF · DSCET Chennai", "#a6e22e"],
          ["3RD PLACE", "Competitive Programming · HackerRank Problem Solving", "#58d5f5"],
        ]],
        internships: ["internships --verified-4", [
          ["01 · ELEVATE", "SDE Intern (Dec '26–Jan '27) · CredVault · ID: ELVT-CERT-J2H7U", "#bc8cff"],
          ["02 · EDVYRO", "Cyber Security (1–31 Oct 2026) · STRIDE · ID: EDV-OCT26TOOCT26-057", "#a6e22e"],
          ["03 · NETWORKWALKS", "Cybersecurity (20 Dec 2026) · Traffic Ops · No: NW-83-L9M", "#58d5f5"],
          ["04 · THIRANEX", "Cyber Security (26 Nov–25 Dec 2026) · ID: THX-NOV2626-324", "#f2c94c"],
        ]],
        labs: ["ls -la ./security-labs", [
          ["WRITEUPS", "ctf-writeups (Shaastra · ISACA · Cyber-X)", "#f2c94c"],
          ["NETWORK", "Packet-sniffer · Port-scanner · Reverse-shell", "#58d5f5"],
          ["AUDIT", "Password-cracker · Password-security-analyzer · Key-logger · Malware-simulator", "#ff5c8a"],
        ]],
        projects: ["ls -la ./engineering-builds", [
          ["LIVE PROD", "ECHO (Vercel + Neon PG) · Life-XP · Museum of Almost (3D)", "#a6e22e"],
          ["3D & AI", "FloatChat (4D WebGL + DuckDB) · Findra (Local RAG) · Aizen", "#58d5f5"],
          ["TOOLS", "Slythexa (Security Scanner) · Codi Craft (Flask AI)", "#bc8cff"],
        ]],
        help: ["help --commands", [
          ["COMMANDS", "dossier | honors | internships | labs | projects | whoami | sec | dev | clear", "#58d5f5"],
          ["TIP", "Move your mouse anywhere to tilt 3D cards & steer the 3D manifold!", "#a6e22e"],
        ]],
      }};

      document.querySelectorAll(".preset-btn").forEach(b => {{
        b.addEventListener("click", () => {{
          const c = b.dataset.cmd;
          if (c === "clear") {{ termBody.innerHTML = ""; return; }}
          if (COMMANDS[c]) printRows(...COMMANDS[c]);
        }});
      }});

      termInput.addEventListener("keydown", e => {{
        if (e.key !== "Enter") return;
        const raw = termInput.value.trim().toLowerCase();
        termInput.value = "";
        if (!raw) return;
        if (raw === "clear") {{ termBody.innerHTML = ""; return; }}
        if (raw === "sec") {{ setMode("sec"); printRows("mode --switch sec", [["MODE", "Filtered to SEC::OPS view", "#ff5c8a"]]); return; }}
        if (raw === "dev") {{ setMode("dev"); printRows("mode --switch dev", [["MODE", "Filtered to DEV::BUILD view", "#58d5f5"]]); return; }}
        if (raw === "all") {{ setMode("all"); printRows("mode --switch all", [["MODE", "Showing ALL SYSTEMS", "#a6e22e"]]); return; }}
        if (raw === "whoami" || raw === "certs") {{ printRows(...COMMANDS[raw === "whoami" ? "dossier" : "honors"]); return; }}
        if (COMMANDS[raw]) printRows(...COMMANDS[raw]);
        else printRows(raw, [["ERR", `unknown command '${{raw}}' — try 'help'`, "#ff5c8a"]]);
      }});
      printRows(...COMMANDS.dossier);

      // 5. Real-Time 3D Cursor-Steered Canvas Engine (Torus Knot + 130 Repelling Depth Stars)
      const canvas = document.getElementById("spaceCanvas");
      const ctx = canvas.getContext("2d");
      let W = 0, H = 0, t = 0;

      function resize() {{
        W = canvas.width = window.innerWidth;
        H = canvas.height = window.innerHeight;
      }}
      window.addEventListener("resize", resize);
      resize();

      const particles = Array.from({{ length: 120 }}, () => ({{
        x: Math.random() * 1920,
        y: Math.random() * 1080,
        vx: (Math.random() - 0.5) * 0.45,
        vy: (Math.random() - 0.5) * 0.45,
        r: 1 + Math.random() * 2,
      }}));

      function rot3d(p, rx, ry) {{
        let [x, y, z] = p;
        const cx = Math.cos(rx), sx = Math.sin(rx);
        [y, z] = [y * cx - z * sx, y * sx + z * cx];
        const cy = Math.cos(ry), sy = Math.sin(ry);
        [x, z] = [x * cy + z * sy, -x * sy + z * cy];
        return [x, y, z];
      }}

      function frame() {{
        ax += (mx - ax) * 0.12;
        ay += (my - ay) * 0.12;
        aura.style.left = ax + "px";
        aura.style.top = ay + "px";

        ctx.clearRect(0, 0, W, H);
        const mode = document.body.dataset.mode;
        const primary = mode === "sec" ? "#ff5c8a" : (mode === "dev" ? "#58d5f5" : "#a6e22e");

        if (fxEnabled) t += 0.012;

        // Cursor-repelled interactive constellation particles
        for (let i = 0; i < particles.length; i++) {{
          const p = particles[i];
          if (fxEnabled) {{
            p.x = (p.x + p.vx + W) % W;
            p.y = (p.y + p.vy + H) % H;
          }}
          const dx = p.x - ax, dy = p.y - ay;
          const dist = Math.hypot(dx, dy);
          if (dist < 145 && dist > 1) {{
            const f = (145 - dist) / 145;
            p.x += (dx / dist) * f * 2.2;
            p.y += (dy / dist) * f * 2.2;
          }}
          ctx.fillStyle = dist < 170 ? primary : "rgba(148, 175, 225, 0.35)";
          ctx.beginPath();
          ctx.arc(p.x, p.y, dist < 170 ? p.r * 1.4 : p.r, 0, Math.PI * 2);
          ctx.fill();

          if (dist < 165) {{
            ctx.strokeStyle = primary;
            ctx.globalAlpha = (1 - dist / 165) * 0.25;
            ctx.lineWidth = 1;
            ctx.beginPath();
            ctx.moveTo(p.x, p.y);
            ctx.lineTo(ax, ay);
            ctx.stroke();
            ctx.globalAlpha = 1;
          }}
        }}

        // Center-right floating 3D Torus-Knot steered smoothly by cursor position!
        const steerY = ((ax / Math.max(1, W)) - 0.5) * 1.6 + t;
        const steerX = ((ay / Math.max(1, H)) - 0.5) * 1.2 + 0.45;
        const kcx = W * 0.78, kcy = Math.min(H * 0.45, 340);
        const knotScale = Math.min(W, H) * 0.11;
        ctx.strokeStyle = primary;
        ctx.globalAlpha = 0.22;
        ctx.lineWidth = 1.6;
        ctx.beginPath();
        const N = 64;
        for (let i = 0; i <= N; i++) {{
          const th = (Math.PI * 2 * i) / N;
          const r = 1 + 0.42 * Math.cos(3 * th);
          const pt = rot3d([r * Math.cos(2 * th), r * Math.sin(2 * th), 0.58 * Math.sin(3 * th)], steerX, steerY);
          const persp = 4.8 / (4.8 - pt[2]);
          const sx = kcx + pt[0] * persp * knotScale;
          const sy = kcy - pt[1] * persp * knotScale;
          if (i === 0) ctx.moveTo(sx, sy); else ctx.lineTo(sx, sy);
        }}
        ctx.stroke();
        ctx.globalAlpha = 1;

        requestAnimationFrame(frame);
      }}
      requestAnimationFrame(frame);
    }})();
  </script>
</body>
</html>
"""


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    (ASSETS / "launch-3d.svg").write_text(build_launch_banner(), encoding="utf-8")
    (ROOT / "index.html").write_text(build_index_html(), encoding="utf-8")
    print(f"Generated {ASSETS / 'launch-3d.svg'} and {ROOT / 'index.html'}")


if __name__ == "__main__":
    main()
