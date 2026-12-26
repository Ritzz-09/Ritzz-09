#!/usr/bin/env python3
"""Generate dual-identity 3D SVG stages showcasing Cybersecurity × Software Developer synergy."""

from html import escape
from pathlib import Path

from build_3d_svgs import (
    MONO,
    SANS,
    extruded_panel,
    panel_defs,
    perspective_grid,
    pulse_dot,
    txt,
)

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"


def build_duality() -> str:
    """Split-dimension 3D showcase: SEC::OPS (left) vs DEV::BUILD (right) across a glowing center rift."""
    w, h = 1000, 444
    left_grid = perspective_grid(0, 120, 444, 500, cols=10, rows=6, color="#ff5c8a", opacity=0.14)
    right_grid = perspective_grid(500, 120, 444, 500, cols=10, rows=6, color="#58d5f5", opacity=0.14)

    sec_cards = [
        ("ds1", 36, 118, 424, 90, "#ff5c8a", "01 · CTF & OFFENSIVE SECURITY",
         "1st Place ISACA CTF '26  ·  3rd CYBER-X HUNT",
         "OWASP Top 10 · Web Exploitation · Shaastra Writeups", "0s"),
        ("ds2", 36, 224, 424, 90, "#f5a623", "02 · RECON, TRAFFIC & THREAT LABS",
         "Slythexa · Packet-sniffer · Port-scanner · Malware Lab",
         "Nmap · Wireshark · Burp Suite · ffuf · Reverse-shell", "1.4s"),
        ("ds3", 36, 330, 424, 90, "#f2c94c", "03 · 3× CYBERSECURITY INTERNSHIPS",
         "EdVyro (STRIDE) · Networkwalks · Thiranex",
         "Risk Registers · System Hardening · Salted scrypt Checks", "2.8s"),
    ]
    dev_cards = [
        ("dd1", 540, 118, 424, 90, "#58d5f5", "01 · FULL-STACK & 3D WEBGL",
         "FloatChat (4D Globe) · Museum of Almost · Life-XP",
         "TypeScript · React 18 · Next.js · Three.js · DuckDB", "0.7s"),
        ("dd2", 540, 224, 424, 90, "#a6e22e", "02 · LOCAL-FIRST AI & DATA SYSTEMS",
         "ECHO (Neon Postgres Live) · Findra · Aizen · Codi Craft",
         "Python · FastAPI · Flask · Ollama 7B · Groq LPU · OCR", "2.1s"),
        ("dd3", 540, 330, 424, 90, "#bc8cff", "03 · SDE TRACK & COMPETITIVE PROG.",
         "ELEVATE SDE Intern (CredVault) · 3rd HackerRank",
         "Modular REST APIs · SQLite Persistence · Auth Workflows", "3.5s"),
    ]

    defs = "".join(panel_defs(c[0], c[5]) for c in sec_cards + dev_cards)
    cards_svg = []
    for gid, x, y, cw, ch, acc, head, l1, l2, beg in sec_cards + dev_cards:
        cards_svg.append(extruded_panel(x, y, cw, ch, 7, acc, gid, 13, "7s", beg))
        cards_svg.append(pulse_dot(x + 20, y + 24, 3.4, acc, "2.6s", beg))
        cards_svg.append(txt(x + 32, y + 27.5, head, font_family=MONO, font_size="10", font_weight="700", fill=acc, letter_spacing="0.08em"))
        cards_svg.append(txt(x + 20, y + 52, l1, font_size="13", font_weight="700", fill="#f1f5f9"))
        cards_svg.append(txt(x + 20, y + 72, l2, font_family=MONO, font_size="10.5", fill="#9aa7bd"))

    # Animated sparks bridging the left & right halves across the center rift
    bridges = []
    for k, (by, col1, col2, dur) in enumerate([
        (163, "#ff5c8a", "#58d5f5", "3.4s"),
        (269, "#f5a623", "#a6e22e", "4.0s"),
        (375, "#f2c94c", "#bc8cff", "4.6s"),
    ]):
        bridges.append(
            f'<line x1="464" y1="{by}" x2="536" y2="{by}" stroke="#58d5f5" stroke-width="1.2" stroke-opacity="0.4" stroke-dasharray="3 3" />'
            f'<circle cx="464" cy="{by}" r="3.2" fill="{col1}">'
            f'<animate attributeName="cx" values="464;536;464" dur="{dur}" repeatCount="indefinite" />'
            f'<animate attributeName="fill" values="{col1};{col2};{col1}" dur="{dur}" repeatCount="indefinite" /></circle>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Dual-Core 3D Identity: Cybersecurity vs Software Developer">
  <defs>
    <clipPath id="duClip"><rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" /></clipPath>
    <linearGradient id="duBg" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#140912" />
      <stop offset="48%" stop-color="#090c16" />
      <stop offset="52%" stop-color="#080e1a" />
      <stop offset="100%" stop-color="#07131e" />
    </linearGradient>
    <linearGradient id="riftBeam" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#ff5c8a" stop-opacity="0" />
      <stop offset="25%" stop-color="#ff5c8a" stop-opacity="0.75" />
      <stop offset="50%" stop-color="#ffffff" stop-opacity="0.9" />
      <stop offset="75%" stop-color="#58d5f5" stop-opacity="0.75" />
      <stop offset="100%" stop-color="#58d5f5" stop-opacity="0" />
    </linearGradient>
    {defs}
  </defs>

  <g clip-path="url(#duClip)">
    <rect width="{w}" height="{h}" fill="url(#duBg)" />
    {left_grid}
    {right_grid}

    <!-- Center 3D energy rift -->
    <line x1="500" y1="16" x2="500" y2="{h - 16}" stroke="url(#riftBeam)" stroke-width="2" />
    <circle cx="500" cy="40" r="18" fill="#58d5f5" opacity="0.14">
      <animate attributeName="r" values="14;24;14" dur="3.6s" repeatCount="indefinite" />
    </circle>

    <!-- Left Header -->
    {txt(36, 42, "SIDE A  ·  SEC::OPS", font_family=MONO, font_size="11", font_weight="700", fill="#ff5c8a", letter_spacing="0.12em")}
    {txt(36, 74, "Cybersecurity Analyst", font_size="25", font_weight="800", fill="#ffffff", letter_spacing="-0.02em")}
    {txt(36, 95, "Break to understand · Threat hunting · Forensics", font_size="12", fill="#9aa7bd")}

    <!-- Right Header -->
    {txt(964, 42, "SIDE B  ·  DEV::BUILD", font_family=MONO, font_size="11", font_weight="700", fill="#58d5f5", text_anchor="end", letter_spacing="0.12em")}
    {txt(964, 74, "Software Developer", font_size="25", font_weight="800", fill="#ffffff", text_anchor="end", letter_spacing="-0.02em")}
    {txt(964, 95, "Build to scale · Full-stack · Local AI · 3D Web", font_size="12", fill="#9aa7bd", text_anchor="end")}

    <!-- Center Live Interactive-Style Sliding Mode Toggle Switch (SEC <-> DEV) -->
    <rect x="404" y="20" width="192" height="32" rx="16" fill="#0b101b" stroke="#2d3b55" stroke-width="1.3" />
    {txt(438, 40, "SEC", font_family=MONO, font_size="10.5", font_weight="800", fill="#ff5c8a", text_anchor="middle", letter_spacing="0.08em")}
    {txt(562, 40, "DEV", font_family=MONO, font_size="10.5", font_weight="800", fill="#58d5f5", text_anchor="middle", letter_spacing="0.08em")}
    <rect x="466" y="26" width="68" height="20" rx="10" fill="#151f33" stroke="#334155" stroke-width="1" />
    <rect x="469" y="29" width="26" height="14" rx="7" fill="#ff5c8a">
      <animate attributeName="x" values="469;505;505;469;469" keyTimes="0;0.14;0.5;0.64;1" dur="7s" repeatCount="indefinite" />
      <animate attributeName="fill" values="#ff5c8a;#58d5f5;#58d5f5;#ff5c8a;#ff5c8a" keyTimes="0;0.14;0.5;0.64;1" dur="7s" repeatCount="indefinite" />
    </rect>
    <circle cx="500" cy="70" r="2.6" fill="#ffffff" opacity="0.8">
      <animate attributeName="cy" values="70;410;70" dur="5.2s" repeatCount="indefinite" />
      <animate attributeName="fill" values="#ff5c8a;#58d5f5;#ff5c8a" dur="5.2s" repeatCount="indefinite" />
    </circle>

    {"".join(bridges)}
    {"".join(cards_svg)}
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="#243044" stroke-width="1.4" />
</svg>
'''


def build_dev_blueprints() -> str:
    """8-module 3D Software Engineering & Creative 3D command deck (mirrors labs-3d.svg)."""
    w, h = 1000, 332
    grid = perspective_grid(0, 90, 332, 1000, cols=16, rows=5, color="#58d5f5", opacity=0.08)
    modules = [
        ("db1", "#58d5f5", "4D WEBGL", "FloatChat", "ARGO globe + DuckDB analytics"),
        ("db2", "#bc8cff", "THREE.JS", "Museum of Almost", "3D interactive exhibit gallery"),
        ("db3", "#a6e22e", "GRAPH DB", "ECHO", "Evidence graph + Neon Postgres"),
        ("db4", "#f2c94c", "LOCAL RAG", "Findra", "EN/TA semantic + OCR engine"),
        ("db5", "#bc8cff", "FULL-STACK", "CredVault", "REST API + SQLite + auth"),
        ("db6", "#58d5f5", "AI CHAT", "Aizen", "Ollama 7B + Groq FastAPI UI"),
        ("db7", "#a6e22e", "NEXT.JS", "Life-XP", "Gamified habit RPG on Vercel"),
        ("db8", "#f5a623", "CODE AI", "Codi Craft", "Prompt-to-code Flask assistant"),
    ]
    defs = "".join(panel_defs(m[0], m[1]) for m in modules)
    parts = []
    cw, ch, gap = 218, 106, 16
    for i, (gid, acc, tag, name, desc) in enumerate(modules):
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

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Software Engineering and Creative 3D Blueprints">
  <defs>
    <clipPath id="dbClip"><rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" /></clipPath>
    <linearGradient id="dbBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#070a12" />
      <stop offset="50%" stop-color="#0a1420" />
      <stop offset="100%" stop-color="#070a12" />
    </linearGradient>
    {defs}
  </defs>
  <g clip-path="url(#dbClip)">
    <rect width="{w}" height="{h}" fill="url(#dbBg)" />
    {grid}
    {txt(40, 38, "SOFTWARE ENGINEERING  ·  8 PRODUCTION SYSTEMS", font_family=MONO, font_size="11.5", font_weight="700", fill="#58d5f5", letter_spacing="0.12em")}
    {txt(w - 40, 38, "3D WEB  ·  FULL-STACK  ·  LOCAL AI", font_family=MONO, font_size="10.5", fill="#6e7c94", text_anchor="end", letter_spacing="0.06em")}
    {"".join(parts)}
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="#243044" stroke-width="1.4" />
</svg>
'''


def build_battle_matrix() -> str:
    """4 convergence bridges showing how Cybersecurity + Software Dev fuse into shipped systems."""
    w, h = 1000, 338
    grid = perspective_grid(0, 86, 338, 1000, cols=16, rows=5, color="#bc8cff", opacity=0.08)
    rows = [
        ("bm1", 66, "Digital Forensics + PCAP", "Graph Modeling + Neon Postgres", "ECHO", "#a6e22e", "0s"),
        ("bm2", 132, "Salted scrypt + Auth Rules", "REST API + SQLite Persistence", "CredVault & Thiranex", "#bc8cff", "0.8s"),
        ("bm3", 198, "Port Recon + Header Audit", "Concurrent Python CLI + JSON", "Slythexa & Scanner", "#f5a623", "1.6s"),
        ("bm4", 264, "Offline Privacy & Airgap", "FastAPI + OCR + Ollama 7B", "Findra & Aizen", "#58d5f5", "2.4s"),
    ]
    defs = "".join(panel_defs(r[0], r[5]) for r in rows)
    parts = []
    for gid, y, sec_in, dev_in, out, acc, beg in rows:
        # Left SEC node
        parts.append(f'<rect x="40" y="{y}" width="266" height="48" rx="10" fill="#140c16" stroke="#ff5c8a" stroke-opacity="0.45" stroke-width="1.1" />')
        parts.append(txt(56, y + 18, "SEC INPUT", font_family=MONO, font_size="8.5", font_weight="700", fill="#ff5c8a", letter_spacing="0.08em"))
        parts.append(txt(56, y + 36, sec_in, font_size="12.2", fill="#e6edf3"))

        # Center DEV node
        parts.append(f'<rect x="348" y="{y}" width="266" height="48" rx="10" fill="#0b1522" stroke="#58d5f5" stroke-opacity="0.45" stroke-width="1.1" />')
        parts.append(txt(364, y + 18, "DEV ENGINE", font_family=MONO, font_size="8.5", font_weight="700", fill="#58d5f5", letter_spacing="0.08em"))
        parts.append(txt(364, y + 36, dev_in, font_size="12.2", fill="#e6edf3"))

        # Connecting bus + animated pulse
        parts.append(f'<line x1="306" y1="{y + 24}" x2="348" y2="{y + 24}" stroke="#ff5c8a" stroke-width="1.4" stroke-opacity="0.6" />')
        parts.append(f'<line x1="614" y1="{y + 24}" x2="664" y2="{y + 24}" stroke="{acc}" stroke-width="1.6" stroke-opacity="0.7" />')
        parts.append(
            f'<circle cx="306" cy="{y + 24}" r="3.2" fill="{acc}">'
            f'<animate attributeName="cx" values="306;348;614;664" dur="3.6s" begin="{beg}" repeatCount="indefinite" />'
            f'<animate attributeName="opacity" values="0;1;1;0" dur="3.6s" begin="{beg}" repeatCount="indefinite" /></circle>'
        )
        parts.append(txt(327, y + 28, "+", font_family=MONO, font_size="13", font_weight="700", fill="#9aa7bd", text_anchor="middle"))
        parts.append(txt(639, y + 28, "→", font_family=MONO, font_size="14", font_weight="700", fill=acc, text_anchor="middle"))

        # Right Shipped Output 3D Slab
        parts.append(extruded_panel(664, y, 296, 48, 5, acc, gid, 10))
        parts.append(pulse_dot(684, y + 24, 3.2, acc, "2.8s", beg))
        parts.append(txt(698, y + 29, out, font_family=MONO, font_size="12.5", font_weight="700", fill="#ffffff"))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Cybersecurity and Software Development Convergence Matrix">
  <defs>
    <clipPath id="bmClip"><rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" /></clipPath>
    <linearGradient id="bmBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#070a12" />
      <stop offset="50%" stop-color="#100e1c" />
      <stop offset="100%" stop-color="#070a12" />
    </linearGradient>
    {defs}
  </defs>
  <g clip-path="url(#bmClip)">
    <rect width="{w}" height="{h}" fill="url(#bmBg)" />
    {grid}
    {txt(40, 38, "CONVERGENCE MATRIX  ·  WHERE SECURITY MEETS ENGINEERING", font_family=MONO, font_size="11.5", font_weight="700", fill="#bc8cff", letter_spacing="0.12em")}
    {txt(w - 40, 38, "SEC + DEV  →  SHIPPED SYSTEMS", font_family=MONO, font_size="10", fill="#6e7c94", text_anchor="end", letter_spacing="0.06em")}
    {"".join(parts)}
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="#243044" stroke-width="1.4" />
</svg>
'''


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    (ASSETS / "duality-3d.svg").write_text(build_duality(), encoding="utf-8")
    (ASSETS / "dev-blueprint-3d.svg").write_text(build_dev_blueprints(), encoding="utf-8")
    (ASSETS / "battle-matrix-3d.svg").write_text(build_battle_matrix(), encoding="utf-8")
    print("Generated 3 dual-identity 3D SVGs in", ASSETS)


if __name__ == "__main__":
    main()
