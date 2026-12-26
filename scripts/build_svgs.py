#!/usr/bin/env python3
"""Generate crisp GitHub-native dark/light SVGs for Ritzz-09/Ritzz-09."""

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

MONO = "'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Helvetica, Arial, sans-serif"

# Tuned directly to GitHub's actual dark (#0d1117) and light (#ffffff) canvases.
THEMES = {
    "dark": {
        "card": "#13171d",
        "border": "#262d38",
        "divider": "#21262d",
        "text": "#e6edf3",
        "muted": "#8b949e",
        "dim": "#6e7681",
        "lime": "#a6e22e",
        "lime_bg": "#1e2a12",
        "cyan": "#58d5f5",
        "cyan_bg": "#112731",
        "gold": "#f2c94c",
        "gold_bg": "#2b2511",
        "pink": "#ff5c8a",
        "pink_bg": "#2f1520",
        "amber": "#f5a623",
        "amber_bg": "#2e2110",
        "glow": "0.10",
    },
    "light": {
        "card": "#f6f8fa",
        "border": "#d0d7de",
        "divider": "#d8dee4",
        "text": "#1f2328",
        "muted": "#59636e",
        "dim": "#818b98",
        "lime": "#3f6f00",
        "lime_bg": "#e6f2d0",
        "cyan": "#0969a2",
        "cyan_bg": "#ddf0fa",
        "gold": "#9a6700",
        "gold_bg": "#fbf1d0",
        "pink": "#bf1e5a",
        "pink_bg": "#fce4ed",
        "amber": "#b35900",
        "amber_bg": "#fbeddc",
        "glow": "0.06",
    },
}


def t(x: float, y: float, text: str, **attrs: str) -> str:
    defaults = {"font-family": SANS, "font-size": "13"}
    defaults.update({k.replace("_", "-"): str(v) for k, v in attrs.items()})
    attr_str = " ".join(f'{k}="{v}"' for k, v in defaults.items())
    return f'<text x="{x}" y="{y}" {attr_str}>{escape(text)}</text>'


def pill(x: float, y: float, label: str, fg: str, bg: str, dot: bool = False) -> str:
    w = max(56, len(label) * 6.8 + (22 if dot else 18))
    px = x - w
    parts = [f'<rect x="{px:.1f}" y="{y}" width="{w:.1f}" height="22" rx="11" fill="{bg}" />']
    if dot:
        parts.append(f'<circle cx="{px + 11:.1f}" cy="{y + 11}" r="3" fill="{fg}" />')
        parts.append(
            t(px + 20, y + 14.5, label, font_family=MONO, font_size="9.5", font_weight="700",
              fill=fg, letter_spacing="0.06em")
        )
    else:
        parts.append(
            t(px + w / 2, y + 14.5, label, font_family=MONO, font_size="9.5", font_weight="700",
              fill=fg, text_anchor="middle", letter_spacing="0.06em")
        )
    return "".join(parts)


def svg_wrap(w: int, h: int, body: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'width="{w}" height="{h}" role="img">\n{body}\n</svg>\n'
    )


def build_project_card(
    c: dict,
    idx: str,
    title: str,
    badge: str,
    accent_key: str,
    badge_bg_key: str,
    line1: str,
    line2: str,
    stack: str,
    live_dot: bool = False,
) -> str:
    w, h = 440, 162
    fg = c[accent_key]
    bg = c[badge_bg_key]
    cid = f"clip-{idx}"
    gid = f"glow-{idx}"
    body = f"""
  <defs>
    <clipPath id="{cid}">
      <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="12" />
    </clipPath>
    <radialGradient id="{gid}" cx="96%" cy="4%" r="58%">
      <stop offset="0%" stop-color="{fg}" stop-opacity="{c['glow']}" />
      <stop offset="100%" stop-color="{fg}" stop-opacity="0" />
    </radialGradient>
  </defs>

  <g clip-path="url(#{cid})">
    <rect x="0" y="0" width="{w}" height="{h}" fill="{c['card']}" />
    <rect x="0" y="0" width="{w}" height="{h}" fill="url(#{gid})" />
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="12" fill="none" stroke="{c['border']}" stroke-width="1.2" />

  {t(24, 38, idx, font_family=MONO, font_size="11", font_weight="600", fill=c["dim"])}
  {t(48, 39, title, font_size="18", font_weight="700", fill=c["text"], letter_spacing="-0.02em")}
  {pill(w - 22, 21, badge, fg, bg, dot=live_dot)}

  {t(24, 74, line1, font_size="13", fill=c["muted"])}
  {t(24, 95, line2, font_size="13", fill=c["muted"])}

  <line x1="24" y1="120" x2="{w - 24}" y2="120" stroke="{c['divider']}" stroke-width="1" />
  {t(24, 141, stack, font_family=MONO, font_size="11", fill=fg)}
  {t(w - 24, 142, "↗", font_family=MONO, font_size="14", fill=c["dim"], text_anchor="end")}
"""
    return svg_wrap(w, h, body)


def build_arsenal(c: dict) -> str:
    w, h = 880, 198
    cols = [
        ("SECURITY", c["pink"], [
            "Kali Linux", "Burp Suite", "Wireshark · PCAP", "Nmap · ffuf", "OWASP Top 10", "CyberChef · Binwalk"
        ]),
        ("LANGUAGES", c["lime"], [
            "Python 3", "TypeScript", "JavaScript (ES6+)", "C / C++", "Bash / POSIX", "SQL · DuckDB"
        ]),
        ("WEB · DATA · AI", c["cyan"], [
            "React 18 · Next.js", "Vite · Tailwind CSS", "FastAPI · Flask", "Neon Postgres", "4D WebGL", "Ollama · Groq API"
        ]),
        ("ENVIRONMENT", c["gold"], [
            "Linux (Debian / Arch)", "Git · GitHub Actions", "Vercel", "Postman", "VS Code", "Local-First Tooling"
        ]),
    ]
    parts = []
    cw = (w - 48) / 4
    for i, (heading, col, lines) in enumerate(cols):
        x = 28 + i * cw
        if i > 0:
            parts.append(f'<line x1="{x - 16}" y1="24" x2="{x - 16}" y2="{h - 22}" stroke="{c["divider"]}" stroke-width="1" />')
        parts.append(f'<circle cx="{x + 3}" cy="29" r="3" fill="{col}" />')
        parts.append(t(x + 12, 33, heading, font_family=MONO, font_size="10.5", font_weight="700", fill=c["muted"], letter_spacing="0.09em"))
        for j, item in enumerate(lines):
            parts.append(t(x, 63 + j * 22, item, font_family=MONO, font_size="12", fill=c["text"]))

    body = f"""
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="12" fill="{c['card']}" stroke="{c['border']}" stroke-width="1.2" />
  {"".join(parts)}
"""
    return svg_wrap(w, h, body)


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    # Remove retired v1 SVGs so assets/ holds only active files.
    for old in ASSETS.glob("*.svg"):
        old.unlink()

    cards = [
        ("card-echo", "01", "ECHO", "LIVE", "lime", "lime_bg",
         "Evidence continuity graph for cybercrime",
         "reconstruction & integrity verification.",
         "Python · Neon Postgres · Vercel", True),
        ("card-findra", "02", "Findra", "LOCAL AI", "cyan", "cyan_bg",
         "Search messy folders by meaning, quotes,",
         "or OCR text — locally in English & Tamil.",
         "Python · Embeddings · OCR", False),
        ("card-floatchat", "03", "FloatChat", "4D WEBGL", "pink", "pink_bg",
         "Conversational ARGO ocean intelligence",
         "with sub-10ms DuckDB analytics.",
         "TypeScript · React · FastAPI · DuckDB", False),
        ("card-slythexa", "04", "Slythexa", "SECURITY", "amber", "amber_bg",
         "Modular Python network recon with port",
         "scanning, banners & JSON reporting.",
         "Python · Sockets · Threading", False),
    ]

    for mode, c in THEMES.items():
        (ASSETS / f"arsenal-{mode}.svg").write_text(build_arsenal(c), encoding="utf-8")
        for spec in cards:
            (ASSETS / f"{spec[0]}-{mode}.svg").write_text(build_project_card(c, *spec[1:]), encoding="utf-8")

    print(f"Generated {len(list(ASSETS.glob('*.svg')))} active SVG files in {ASSETS}")


if __name__ == "__main__":
    main()
