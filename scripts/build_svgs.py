#!/usr/bin/env python3
"""Generate paired dark/light Monokai Editorial OS SVGs for Ritzz-09/Ritzz-09."""

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

MONO = "'Fira Code', 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Helvetica, Arial, sans-serif"

THEMES = {
    "dark": {
        "canvas": "#0d1117",
        "card": "#171814",
        "card_alt": "#1d1e19",
        "bar": "#131410",
        "border": "#34332a",
        "border_gold": "#9a8f45",
        "text": "#f2f1e8",
        "muted": "#9c9a89",
        "dim": "#6e6c5e",
        "lime": "#a6e22e",
        "lime_bg": "#243014",
        "cyan": "#66d9ef",
        "cyan_bg": "#152b31",
        "gold": "#e6db74",
        "gold_bg": "#2f2c17",
        "pink": "#f92672",
        "pink_bg": "#331422",
        "amber": "#fd971f",
        "amber_bg": "#332211",
        "purple": "#ae81ff",
        "divider": "#2a2922",
        "glow": "0.14",
    },
    "light": {
        "canvas": "#ffffff",
        "card": "#f8f8f3",
        "card_alt": "#f1f0e8",
        "bar": "#ecebe2",
        "border": "#d6d3c4",
        "border_gold": "#b59a2d",
        "text": "#1f2328",
        "muted": "#595748",
        "dim": "#7a7868",
        "lime": "#4a7a00",
        "lime_bg": "#e7f2d2",
        "cyan": "#0a6a82",
        "cyan_bg": "#dff2f6",
        "gold": "#866800",
        "gold_bg": "#f6f0d1",
        "pink": "#b81750",
        "pink_bg": "#fbe4ec",
        "amber": "#a85600",
        "amber_bg": "#f9ebd8",
        "purple": "#6639ba",
        "divider": "#dfddd0",
        "glow": "0.08",
    },
}


def t(x: float, y: float, text: str, **attrs: str) -> str:
    defaults = {"font-family": SANS, "font-size": "13"}
    defaults.update({k.replace("_", "-"): str(v) for k, v in attrs.items()})
    attr_str = " ".join(f'{k}="{v}"' for k, v in defaults.items())
    return f'<text x="{x}" y="{y}" {attr_str}>{escape(text)}</text>'


def pill(x: float, y: float, w: float, label: str, fg: str, bg: str, dot: bool = False) -> str:
    parts = [f'<rect x="{x}" y="{y}" width="{w}" height="22" rx="11" fill="{bg}" />']
    tx = x + w / 2
    anchor = "middle"
    if dot:
        parts.append(f'<circle cx="{x + 12}" cy="{y + 11}" r="3" fill="{fg}" />')
        tx = x + 21
        anchor = "start"
    parts.append(
        t(tx, y + 14.5, label, font_family=MONO, font_size="9.5", font_weight="700",
          fill=fg, text_anchor=anchor, letter_spacing="0.06em")
    )
    return "".join(parts)


def svg_wrap(w: int, h: int, body: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img">\n{body}\n</svg>\n'
    )


def build_operator(c: dict) -> str:
    w, h = 880, 214
    rows = [
        ("OPERATOR", "Rithish S P  (@Ritzz-09)", c["text"]),
        ("ACADEMICS", "B.E. CSE · Jerusalem College of Engineering", c["text"]),
        ("FOCUS", "Web Exploitation · Forensics · Local AI", c["cyan"]),
        ("INTERNSHIPS", "EdVyro · Networkwalks · Thiranex", c["lime"]),
        ("CTF TEAMS", "FLAGGERS UNITED · NU11 H0R1Z0N", c["muted"]),
    ]
    honors = [
        ("1ST", "ISACA CTF 2026", "Secure AI Summit · 19 Sep 2026", c["gold"], c["gold_bg"]),
        ("3RD", "CYBER-X HUNT CTF", "DSCET Chennai · Sep 2026", c["lime"], c["lime_bg"]),
        ("3RD", "Competitive Programming", "HackerRank · May 2026", c["cyan"], c["cyan_bg"]),
    ]

    left_lines = []
    for i, (k, v, vc) in enumerate(rows):
        y = 74 + i * 26
        left_lines.append(
            t(24, y, f"{k:<11}", font_family=MONO, font_size="11", font_weight="600", fill=c["dim"], letter_spacing="0.04em")
        )
        left_lines.append(
            t(126, y, v, font_family=MONO, font_size="12", fill=vc)
        )

    right_lines = [
        t(542, 60, "RECOGNITION · 2026", font_family=MONO, font_size="10", font_weight="700",
          fill=c["gold"], letter_spacing="0.1em"),
    ]
    for i, (rank, title, sub, fg, bg) in enumerate(honors):
        y = 76 + i * 42
        right_lines.append(pill(542, y + 3, 46, rank, fg, bg))
        right_lines.append(t(600, y + 14, title, font_size="13", font_weight="600", fill=c["text"]))
        right_lines.append(t(600, y + 29, sub, font_family=MONO, font_size="10.5", fill=c["muted"]))

    body = f"""
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="12" fill="{c['card']}" stroke="{c['border']}" stroke-width="1.2" />
  <rect x="1.5" y="1.5" width="{w - 3}" height="32" rx="11" fill="{c['bar']}" />
  <rect x="1.5" y="20" width="{w - 3}" height="14" fill="{c['bar']}" />
  <line x1="1" y1="34" x2="{w - 1}" y2="34" stroke="{c['divider']}" stroke-width="1" />
  <circle cx="20" cy="17.5" r="4.5" fill="{c['pink']}" />
  <circle cx="35" cy="17.5" r="4.5" fill="{c['gold']}" />
  <circle cx="50" cy="17.5" r="4.5" fill="{c['lime']}" />
  {t(68, 21, "ritzz-09@sec-node — operator_dossier.sys", font_family=MONO, font_size="11", fill=c["muted"])}
  {t(w - 22, 21, "INDIA · IST", font_family=MONO, font_size="10", fill=c["dim"], text_anchor="end", letter_spacing="0.06em")}

  {"".join(left_lines)}

  <line x1="518" y1="48" x2="518" y2="{h - 18}" stroke="{c['divider']}" stroke-width="1" />
  {"".join(right_lines)}
"""
    return svg_wrap(w, h, body)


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
    w, h = 432, 158
    fg = c[accent_key]
    bg = c[badge_bg_key]
    bw = max(56, len(badge) * 7 + (22 if live_dot else 16))
    body = f"""
  <defs>
    <radialGradient id="g-{idx}" cx="95%" cy="5%" r="55%">
      <stop offset="0%" stop-color="{fg}" stop-opacity="{c['glow']}" />
      <stop offset="100%" stop-color="{fg}" stop-opacity="0" />
    </radialGradient>
  </defs>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="12" fill="{c['card']}" stroke="{c['border']}" stroke-width="1.2" />
  <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="11" fill="url(#g-{idx})" />
  <line x1="20" y1="1.5" x2="72" y2="1.5" stroke="{fg}" stroke-width="2" stroke-linecap="round" opacity="0.85" />

  {t(22, 34, idx, font_family=MONO, font_size="11", font_weight="700", fill=c["dim"])}
  {t(46, 35, title, font_size="17", font_weight="700", fill=c["text"], letter_spacing="-0.01em")}
  {pill(w - bw - 20, 18, bw, badge, fg, bg, dot=live_dot)}

  {t(22, 70, line1, font_size="12.5", fill=c["muted"])}
  {t(22, 89, line2, font_size="12.5", fill=c["muted"])}

  <line x1="22" y1="116" x2="{w - 22}" y2="116" stroke="{c['divider']}" stroke-width="1" />
  {t(22, 137, stack, font_family=MONO, font_size="11", fill=fg)}
  {t(w - 22, 137, "↗", font_family=MONO, font_size="14", fill=c["dim"], text_anchor="end")}
"""
    return svg_wrap(w, h, body)


def build_labs(c: dict) -> str:
    w, h = 880, 212
    left = [
        ("ctf-writeups/", "Shaastra CTF writeups (NU11 H0R1Z0N)", c["gold"]),
        ("Packet-sniffer/", "Raw frame & IP protocol analyzer", c["cyan"]),
        ("Port-scanner/", "Mini-Nmap style TCP port discovery", c["lime"]),
        ("Key-logger/", "Sessionized system input monitor", c["amber"]),
    ]
    right = [
        ("Password-cracker/", "MD5 / SHA-1 / SHA-256 + salt check", c["pink"]),
        ("Password-security-analyzer/", "Entropy & vulnerability scoring", c["purple"]),
        ("Reverse-shell/", "Socket client-server command lab", c["cyan"]),
        ("Malware-simulator/", "Controlled behavior & signature lab", c["amber"]),
    ]
    items = []
    for i, (name, desc, color) in enumerate(left):
        y = 74 + i * 32
        items.append(t(24, y, "drwxr-xr-x", font_family=MONO, font_size="11", fill=c["dim"]))
        items.append(t(110, y, name, font_family=MONO, font_size="11.5", font_weight="700", fill=color))
        items.append(t(110, y + 14, desc, font_size="11.5", fill=c["muted"]))
    for i, (name, desc, color) in enumerate(right):
        y = 74 + i * 32
        items.append(t(452, y, "drwxr-xr-x", font_family=MONO, font_size="11", fill=c["dim"]))
        items.append(t(538, y, name, font_family=MONO, font_size="11.5", font_weight="700", fill=color))
        items.append(t(538, y + 14, desc, font_size="11.5", fill=c["muted"]))

    body = f"""
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="12" fill="{c['card']}" stroke="{c['border']}" stroke-width="1.2" />
  <rect x="1.5" y="1.5" width="{w - 3}" height="32" rx="11" fill="{c['bar']}" />
  <rect x="1.5" y="20" width="{w - 3}" height="14" fill="{c['bar']}" />
  <line x1="1" y1="34" x2="{w - 1}" y2="34" stroke="{c['divider']}" stroke-width="1" />
  {t(22, 21, "$ ls -la ~/security-labs", font_family=MONO, font_size="11.5", font_weight="600", fill=c["lime"])}
  {t(w - 22, 21, "8 MODULES · PYTHON & WRITEUPS", font_family=MONO, font_size="10", fill=c["dim"], text_anchor="end", letter_spacing="0.06em")}

  <line x1="434" y1="50" x2="434" y2="{h - 18}" stroke="{c['divider']}" stroke-width="1" />
  {"".join(items)}
"""
    return svg_wrap(w, h, body)


def build_arsenal(c: dict) -> str:
    w, h = 880, 210
    cols = [
        ("SECURITY & RECON", c["pink"], [
            "Kali Linux", "Burp Suite", "Wireshark · PCAP", "Nmap", "ffuf · OWASP Top 10", "CyberChef · Binwalk"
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
        x = 24 + i * cw
        if i > 0:
            parts.append(f'<line x1="{x - 10}" y1="24" x2="{x - 10}" y2="{h - 22}" stroke="{c["divider"]}" stroke-width="1" />')
        parts.append(f'<line x1="{x}" y1="42" x2="{x + 36}" y2="42" stroke="{col}" stroke-width="2" stroke-linecap="round" />')
        parts.append(t(x, 32, heading, font_family=MONO, font_size="10.5", font_weight="700", fill=col, letter_spacing="0.08em"))
        for j, item in enumerate(lines):
            parts.append(t(x, 68 + j * 23, item, font_family=MONO, font_size="12", fill=c["text"]))

    body = f"""
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="12" fill="{c['card']}" stroke="{c['border']}" stroke-width="1.2" />
  {"".join(parts)}
"""
    return svg_wrap(w, h, body)


def build_footer(c: dict) -> str:
    w, h = 880, 56
    body = f"""
  <line x1="0" y1="8" x2="{w}" y2="8" stroke="{c['divider']}" stroke-width="1" />
  <circle cx="8" cy="36" r="3" fill="{c['lime']}" />
  {t(20, 40, "BUILD  ·  ANALYZE  ·  INSPECT  ·  DEFEND", font_family=MONO, font_size="11", font_weight="600", fill=c["muted"], letter_spacing="0.14em")}
  {t(w, 40, "@Ritzz-09 · 2026", font_family=MONO, font_size="11", fill=c["dim"], text_anchor="end")}
"""
    return svg_wrap(w, h, body)


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    cards = [
        ("card-echo", "01", "ECHO", "LIVE · VERCEL", "lime", "lime_bg",
         "Evidence continuity graph for cybercrime",
         "reconstruction and integrity verification.",
         "Python · Neon Postgres · Graphs", True),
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
         "Python · Sockets · Threading · CLI", False),
    ]

    for mode, c in THEMES.items():
        (ASSETS / f"operator-{mode}.svg").write_text(build_operator(c), encoding="utf-8")
        (ASSETS / f"labs-{mode}.svg").write_text(build_labs(c), encoding="utf-8")
        (ASSETS / f"arsenal-{mode}.svg").write_text(build_arsenal(c), encoding="utf-8")
        (ASSETS / f"footer-{mode}.svg").write_text(build_footer(c), encoding="utf-8")
        for spec in cards:
            fname = f"{spec[0]}-{mode}.svg"
            (ASSETS / fname).write_text(build_project_card(c, *spec[1:]), encoding="utf-8")

    print(f"Generated {len(list(ASSETS.glob('*.svg')))} SVG files in {ASSETS}")


if __name__ == "__main__":
    main()
