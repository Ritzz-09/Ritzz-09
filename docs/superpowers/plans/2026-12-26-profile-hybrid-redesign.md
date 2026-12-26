# Ritzz-09 Hybrid Profile Redesign Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Rebuild `Ritzz-09/Ritzz-09` into a cohesive **Monokai Editorial OS** GitHub profile using real dark/light SVG assets, verified achievements, fixed links, and zero stripped inline CSS.

**Architecture:** A single stdlib-only Python generator (`scripts/build_svgs.py`) emits paired `dark` and `light` SVGs into `assets/` from shared Monokai Editorial color tokens. `README.md` embeds them via `<picture>` tags (`prefers-color-scheme`), pairs them with native Markdown tables for Selected Works/Internships/Honors, and keeps the existing `output` branch contribution snake workflow untouched.

**Tech Stack:** Markdown, SVG, Python 3 stdlib (`pathlib`, `html`, `xml.etree.ElementTree` for verification).

**Spec:** `docs/superpowers/specs/2026-12-26-profile-hybrid-redesign-design.md`

## Global Constraints
- Zero inline `style="..."` CSS relied on for visual styling in `README.md`.
- Every SVG has paired `dark` and `light` files (`assets/<name>-dark.svg`, `assets/<name>-light.svg`), self-contained system font stacks, valid XML.
- Broken link `Ritzz-09/codeforge` replaced with `Ritzz-09/codi-craft`.
- LinkedIn profile URL updated to `https://www.linkedin.com/in/rithish-s-p/`.
- Three confirmed honors only: ISACA CTF 2026 (1st Place, links to existing LinkedIn cert post), CYBER-X HUNT 2026 (3rd Prize), HackerRank Problem Solving & Competitive Programming (3rd Place, 17 May 2026 — omit event name and misspelled cert name).
- Keep `.github/workflows/generate-snake.yml` untouched and do not push to `origin` without user confirmation.

## Review Focus
- SVG text overflow or unescaped `&`, `<`, `>` characters in XML.
- Missing local files referenced in `README.md` (no dead links to unuploaded `certs/*.pdf`).
- Dark/light contrast legibility on `#0d1117` and `#ffffff` GitHub canvases.
- `lofi_banner.svg` valid XML after cursor and copy edits.
- Accurate repo URLs verified against the GitHub API snapshot.

---

### Task 1: Polish `lofi_banner.svg` and create `certs/README.md`
**Files:**
- Modify: `lofi_banner.svg:112-130`
- Create: `certs/README.md`
- [x] Update terminal status line from `"Aspiring Cybersecurity Student"` to `"Security Analyst · CTF #1 · Builder"`.
- [x] Remove duplicate `_` character behind blinking cursor rect and align cursor cleanly after `$ `.
- [x] Add `certs/README.md` documenting certificate drop-in filenames without adding broken links to `README.md`.

### Task 2: Build `scripts/build_svgs.py` and generate paired SVGs
**Files:**
- Create: `scripts/build_svgs.py`
- Generate: `assets/{operator,card-echo,card-findra,card-floatchat,card-slythexa,labs,arsenal,footer}-{dark,light}.svg`
- [x] Write stdlib-only generator using shared dark/light Monokai Editorial palettes and XML escaping.
- [x] Run `python3 scripts/build_svgs.py` and verify every generated SVG parses cleanly with `xml.etree.ElementTree`.

### Task 3: Rewrite `README.md` cleanly
**Files:**
- Modify: `README.md`
- [x] Replace old stripped-CSS HTML cards, duplicated Mermaid graphs, and broken `codeforge` link with the hybrid `<picture>` SVG + native Markdown layout.
- [x] Verify adaptive `<picture>` embeds for existing `origin/output` snake SVGs.
- [x] Run automated checks on `README.md`: all local `assets/*.svg` paths exist, zero `codeforge` references, zero `style="` attributes, zero `Neutral`/`Neurotron`/`Ritsish` strings, all SVG files parse as valid XML.

### Task 4: Visual preview & local commit check
- [x] Generate an interactive standalone HTML preview artifact embedding the actual generated dark/light SVGs so the user can inspect the finished page before pushing.
- [x] Review `git status` and leave changes staged/committed locally (no push until user confirms).
