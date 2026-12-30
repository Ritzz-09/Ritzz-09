#!/usr/bin/env python3
"""Generate live auto-syncing GitHub telemetry SVG (with GitHub REST API + fallback) and interactive toggle switch bars."""

from datetime import datetime, timezone
from html import escape
import json
import os
from pathlib import Path
import sys
import urllib.request

from build_3d_svgs import MONO, extruded_panel, panel_defs, perspective_grid, pulse_dot, txt

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

USERNAME = "Ritzz-09"
FALLBACK_STATS = {
    "public_repos": 23,
    "followers": 66,
    "stars": 0,
    "top_langs": [("Python", 16), ("JavaScript", 3), ("TypeScript", 2), ("HTML", 1)],
    "latest_repo": "Ritzz-09",
    "sync_label": "LIVE · AUTO-SYNC 6H",
}


def fetch_github_stats() -> dict:
    """Fetch live public metrics from GitHub API when network is permitted; fall back cleanly offline."""
    headers = {"User-Agent": "Ritzz-09-LiveStats"}
    token = os.environ.get("GITHUB_TOKEN", "")
    if token:
        headers["Authorization"] = f"Bearer {token}"

    def _get(url: str) -> dict | list:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=8) as resp:
            return json.loads(resp.read().decode("utf-8"))

    try:
        user = _get(f"https://api.github.com/users/{USERNAME}")
        repos = _get(f"https://api.github.com/users/{USERNAME}/repos?per_page=100&sort=pushed")
        langs: dict[str, int] = {}
        byte_weighted = False
        for r in repos:
            # With GITHUB_TOKEN (e.g. GitHub Actions cron), aggregate true per-repo language bytes across all languages.
            if token and r.get("languages_url") and not r.get("fork"):
                try:
                    lang_bytes = _get(r["languages_url"])
                    for lname, bcount in lang_bytes.items():
                        langs[lname] = langs.get(lname, 0) + int(bcount)
                    byte_weighted = True
                    continue
                except Exception:
                    pass
            lang = r.get("language")
            if lang:
                langs[lang] = langs.get(lang, 0) + 1
        all_langs = sorted(langs.items(), key=lambda x: -x[1]) or FALLBACK_STATS["top_langs"]
        now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
        return {
            "public_repos": int(user.get("public_repos", FALLBACK_STATS["public_repos"])),
            "followers": int(user.get("followers", FALLBACK_STATS["followers"])),
            "stars": sum(int(r.get("stargazers_count", 0)) for r in repos),
            "top_langs": all_langs,
            "byte_weighted": byte_weighted,
            "latest_repo": repos[0]["name"] if repos else FALLBACK_STATS["latest_repo"],
            "sync_label": f"SYNCED {now_utc}",
        }
    except Exception:
        return dict(FALLBACK_STATS)


def build_live_stats(stats: dict | None = None) -> str:
    """Live auto-updating 3D GitHub telemetry console with ECG wave, language bars & live switch."""
    data = stats or fetch_github_stats()
    w, h = 1000, 342
    grid = perspective_grid(0, 118, 342, 1000, cols=16, rows=5, color="#a6e22e", opacity=0.08)

    # Top 4 live telemetry metric cards
    metrics = [
        ("ls0", 40, "#a6e22e", f"{data['public_repos']}", "PUBLIC REPOS", "Live GitHub Index", "0s"),
        ("ls1", 274, "#58d5f5", f"{data['followers']}", "FOLLOWERS", "Active Community", "1.2s"),
        ("ls2", 508, "#f2c94c", "3×", "PODIUM WINS", "ISACA · CyberX · HR", "2.4s"),
        ("ls3", 742, "#bc8cff", "4×", "INTERNSHIPS", "ELEVATE · EdVyro · NW · TN", "3.6s"),
    ]
    defs = "".join(panel_defs(m[0], m[2]) for m in metrics)
    defs += panel_defs("lsEcg", "#ff5c8a") + panel_defs("lsLang", "#58d5f5")

    m_svg = []
    for gid, x, acc, big, label, sub, beg in metrics:
        m_svg.append(extruded_panel(x, 60, 218, 102, 7, acc, gid, 14, "6.5s", beg))
        m_svg.append(pulse_dot(x + 22, 82, 3.6, acc, "2.2s", beg))
        m_svg.append(txt(x + 34, 86, label, font_family=MONO, font_size="9.5", font_weight="700", fill=acc, letter_spacing="0.06em"))
        m_svg.append(txt(x + 20, 128, big, font_size="30", font_weight="800", fill="#ffffff"))
        m_svg.append(txt(x + 20, 148, sub, font_family=MONO, font_size="9.5", fill="#8b97ac"))

    # Bottom-left: Live ECG Signal Heartbeat + Latest Push
    ecg_panel = extruded_panel(40, 182, 452, 134, 7, "#ff5c8a", "lsEcg", 14, "7s", "0.5s")
    ecg_pts = "64,258 118,258 134,242 146,274 162,222 178,284 194,258 248,258 264,246 276,268 292,228 308,280 322,258 466,258"
    ecg_xy = [
        (64, 258), (118, 258), (134, 242), (146, 274), (162, 222), (178, 284),
        (194, 258), (248, 258), (264, 246), (276, 268), (292, 228), (308, 280),
        (322, 258), (466, 258),
    ]
    exv = ";".join(str(p[0]) for p in ecg_xy)
    eyv = ";".join(str(p[1]) for p in ecg_xy)
    ecg_wave = (
        f'<polyline points="{ecg_pts}" fill="none" stroke="#ff5c8a" stroke-opacity="0.25" stroke-width="2" stroke-linejoin="round" />'
        f'<polyline points="{ecg_pts}" fill="none" stroke="#ff5c8a" stroke-width="2.2" stroke-linejoin="round" stroke-dasharray="140 360">'
        f'<animate attributeName="stroke-dashoffset" values="500;0" dur="3.4s" repeatCount="indefinite" /></polyline>'
        f'<circle cx="64" cy="258" r="4" fill="#ffffff">'
        f'<animate attributeName="cx" values="{exv}" dur="3.4s" repeatCount="indefinite" />'
        f'<animate attributeName="cy" values="{eyv}" dur="3.4s" repeatCount="indefinite" /></circle>'
    )

    # Bottom-right: Live Repository Language Synthesizer Bars (supports 4..20+ languages cleanly)
    lang_panel = extruded_panel(508, 182, 452, 134, 7, "#58d5f5", "lsLang", 14, "7s", "1.8s")
    all_langs = data["top_langs"]
    total_l = max(1, sum(c for _, c in all_langs))
    is_bytes = bool(data.get("byte_weighted"))
    lang_cols = ["#a6e22e", "#f2c94c", "#58d5f5", "#bc8cff", "#ff5c8a", "#f5a623", "#38bdf8", "#c084fc"]
    if len(all_langs) <= 5:
        display_rows = [(n, c, f"({c})" if not is_bytes else "") for n, c in all_langs]
        extra_note = "DYNAMIC INDEX ACROSS PUBLIC REPOSITORIES"
    else:
        top4 = [(n, c, f"({c})" if not is_bytes else "") for n, c in all_langs[:4]]
        rest = all_langs[4:]
        rest_sum = sum(c for _, c in rest)
        display_rows = top4 + [("Others", rest_sum, "")]
        extra_names = ", ".join(n for n, _ in rest[:6]) + ("..." if len(rest) > 6 else "")
        extra_note = f"MORE: {extra_names}"

    row_step = 18 if len(display_rows) == 5 else 21
    lang_bars = []
    for idx, (lname, count, suffix) in enumerate(display_rows):
        pct = max(1, round(100 * count / total_l))
        bw = max(14.0, 232 * (pct / 100.0))
        by = 216 + idx * row_step
        col = lang_cols[idx % len(lang_cols)]
        val_txt = f"{pct}% {suffix}".strip()
        lang_bars.append(
            txt(530, by + 9.5, f"{lname}", font_family=MONO, font_size="9.5", font_weight="700", fill="#e6edf3")
            + f'<rect x="646" y="{by}" width="232" height="9" rx="4.5" fill="#131c2b" />'
            + f'<rect x="646" y="{by}" width="{bw:.1f}" height="9" rx="4.5" fill="{col}">'
              f'<animate attributeName="width" values="{max(14.0, bw - 20):.1f};{bw:.1f};{max(14.0, bw - 12):.1f};{bw:.1f}" dur="{3.2 + idx * 0.4:.1f}s" repeatCount="indefinite" /></rect>'
            + txt(940, by + 9.5, val_txt, font_family=MONO, font_size="9", fill=col, text_anchor="end")
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Live GitHub Telemetry Dashboard">
  <defs>
    <clipPath id="lsClip"><rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" /></clipPath>
    <linearGradient id="lsBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#070a12" />
      <stop offset="50%" stop-color="#0a141f" />
      <stop offset="100%" stop-color="#070a12" />
    </linearGradient>
    {defs}
  </defs>
  <g clip-path="url(#lsClip)">
    <rect width="{w}" height="{h}" fill="url(#lsBg)" />
    {grid}
    {pulse_dot(48, 30, 4.2, "#a6e22e", "1.6s")}
    {txt(64, 34, f"LIVE STREAM  ·  {data['sync_label']}", font_family=MONO, font_size="11.5", font_weight="700", fill="#a6e22e", letter_spacing="0.1em")}
    {txt(960, 34, f"LATEST PUSH: {data['latest_repo']}", font_family=MONO, font_size="10", fill="#58d5f5", text_anchor="end", letter_spacing="0.06em")}

    {"".join(m_svg)}
    {ecg_panel}
    {txt(64, 206, "REAL-TIME SIGNAL PULSE  ·  SECURITY x BUILD", font_family=MONO, font_size="10", font_weight="700", fill="#ff5c8a", letter_spacing="0.08em")}
    {txt(468, 206, "ONLINE", font_family=MONO, font_size="9.5", font_weight="700", fill="#a6e22e", text_anchor="end")}
    {ecg_wave}
    {txt(64, 302, "LIVE GITHUB REST TELEMETRY  ·  DYNAMIC PULSE ACTIVE", font_family=MONO, font_size="9", fill="#6e7c94")}

    {lang_panel}
    {txt(530, 204, "MULTI-LANGUAGE INDEX  ·  LIVE STACK", font_family=MONO, font_size="10", font_weight="700", fill="#58d5f5", letter_spacing="0.08em")}
    {"".join(lang_bars)}
    {txt(530, 307, extra_note, font_family=MONO, font_size="8.5", fill="#6e7c94")}
  </g>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="18" fill="none" stroke="#243044" stroke-width="1.4" />
</svg>
'''


def build_toggle_bar(gid: str, accent: str, title: str, subtitle: str, tag: str) -> str:
    """Interactive-looking 3D animated toggle switch header SVG sized for <details><summary>."""
    w, h = 920, 56
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(title)}">
  <defs>
    <linearGradient id="tbBg-{gid}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0e1424" />
      <stop offset="60%" stop-color="#0a101b" />
      <stop offset="100%" stop-color="#111a2d" />
    </linearGradient>
    <linearGradient id="tbSweep-{gid}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0" />
      <stop offset="50%" stop-color="{accent}" stop-opacity="0.18" />
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0" />
    </linearGradient>
    <clipPath id="tbClip-{gid}"><rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="12" /></clipPath>
  </defs>
  <g clip-path="url(#tbClip-{gid})">
    <rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="12" fill="url(#tbBg-{gid})" stroke="{accent}" stroke-opacity="0.55" stroke-width="1.3" />
    <rect x="-140" y="1" width="120" height="{h - 2}" fill="url(#tbSweep-{gid})">
      <animate attributeName="x" values="-140;960;960" keyTimes="0;0.45;1" dur="5.5s" repeatCount="indefinite" />
    </rect>
    {pulse_dot(26, 28, 4.0, accent, "2.0s")}
    {txt(46, 25, title, font_family=MONO, font_size="11.5", font_weight="700", fill="#ffffff", letter_spacing="0.06em")}
    {txt(46, 42, subtitle, font_family=MONO, font_size="9.5", fill="#8b97ac")}

    <!-- Animated sliding pill switch on the right -->
    {txt(772, 32, tag, font_family=MONO, font_size="9.5", font_weight="700", fill=accent, text_anchor="end", letter_spacing="0.08em")}
    <rect x="790" y="16" width="106" height="24" rx="12" fill="#070b14" stroke="{accent}" stroke-opacity="0.7" stroke-width="1.1" />
    {txt(822, 31.5, "TOGGLE", font_family=MONO, font_size="9", font_weight="700", fill="#9aa7bd", text_anchor="middle")}
    <circle cx="868" cy="28" r="7" fill="{accent}">
      <animate attributeName="cx" values="868;880;868" dur="3.6s" repeatCount="indefinite" />
    </circle>
  </g>
</svg>
'''


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    outputs = {
        "toggle-live-3d.svg": build_toggle_bar(
            "tl", "#a6e22e",
            "TOGGLE  ·  LIVE GITHUB TELEMETRY & HEARTBEAT FEED",
            "Synced via GitHub REST API with dynamic live badges  ·  Click bar to expand/collapse",
            "LIVE CONSOLE"
        ),
        "toggle-sec-3d.svg": build_toggle_bar(
            "ts", "#ff5c8a",
            "TOGGLE  ·  OFFENSIVE SECURITY & CTF LAB COMMAND CENTER (8 REPOS)",
            "Click to expand/collapse red-team exploits, packet sniffers, crackers & CTF writeups",
            "SEC::OPS"
        ),
        "toggle-dev-3d.svg": build_toggle_bar(
            "td", "#58d5f5",
            "TOGGLE  ·  FULL-STACK, 4D WEBGL & LOCAL AI ARCHITECTURE",
            "Click to expand/collapse live deployed apps, Next.js/FastAPI blueprints & engine specs",
            "DEV::BUILD"
        ),
        "toggle-manifolds-3d.svg": build_toggle_bar(
            "tmf", "#a6e22e",
            "TOGGLE  ·  3D MATH MANIFOLDS, TESSERACT & TOPOLOGY (5 STAGES)",
            "Click to expand rotating Double Helix, 4D Hypercube, Torus Knot, Convergence Matrix & Mesh",
            "3D MATH"
        ),
        "toggle-arch-3d.svg": build_toggle_bar(
            "tar", "#f2c94c",
            "TOGGLE  ·  CYBER RANGE, SONAR RADAR, STACK & TECH ARSENAL (6 STAGES)",
            "Click to expand Red-Team x Prod Sim, 360° Radar, Exploded Stack, Workflow & Metrics",
            "DEEP DIVE"
        ),
        "toggle-math-3d.svg": build_toggle_bar(
            "tm", "#bc8cff",
            "TOGGLE  ·  3D ENGINE SPECS (GENERATOR SCRIPTS INDEX)",
            "Click to expand/collapse Python projection math, 4D rotations & script documentation",
            "ENGINE SPECS"
        ),
    }
    if "--toggles-only" not in sys.argv:
        outputs["live-stats-3d.svg"] = build_live_stats()
    for name, svg in outputs.items():
        (ASSETS / name).write_text(svg, encoding="utf-8")
    print(f"Generated {len(outputs)} live & toggle SVGs in {ASSETS}")


if __name__ == "__main__":
    main()
