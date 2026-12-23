#!/usr/bin/env python3
"""Generate theme-adaptive activity & languages SVG cards from real GitHub data.

Zero external dependencies (Python 3 stdlib only).
Works both in GitHub Actions (via GITHUB_TOKEN) and locally (via --langs/--contrib JSON files).
"""

import argparse
import datetime
import html
import json
import os
import urllib.request

USERNAME = os.environ.get("GH_USERNAME", "g4rn0x")
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"

THEMES = {
    "dark": {
        "card_bg": "#11161E",
        "border": "#262E3A",
        "text": "#F0F6FC",
        "text_sub": "#9BA3AF",
        "muted": "#7D8590",
        "divider": "#262E3A",
        "bar_bg": "#1B222E",
        "cells": ["#161B22", "#2D1D66", "#512BD4", "#7C3AED", "#C4B5FD"],
        "langs": {
            "C#": "#7C3AED",
            "C++": "#3B82F6",
            "JavaScript": "#E3B341",
            "TSQL": "#2EA043",
            "HTML": "#F0883E",
            "CSS": "#A78BFA",
            "Other": "#6E7681",
        },
    },
    "light": {
        "card_bg": "#FFFFFF",
        "border": "#D8DEE4",
        "text": "#1F2328",
        "text_sub": "#57606A",
        "muted": "#6E7781",
        "divider": "#D8DEE4",
        "bar_bg": "#EAEEF2",
        "cells": ["#EBEEF2", "#E2D6FE", "#B79AF8", "#7C3AED", "#512BD4"],
        "langs": {
            "C#": "#512BD4",
            "C++": "#0969DA",
            "JavaScript": "#BF8700",
            "TSQL": "#1A7F37",
            "HTML": "#BC4C00",
            "CSS": "#8250DF",
            "Other": "#6E7781",
        },
    },
}


def api_get(url, token):
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "User-Agent": "g4rn0x-profile-stats",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def api_graphql(query, variables, token):
    body = json.dumps({"query": query, "variables": variables}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=body,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "g4rn0x-profile-stats",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_live_data(token):
    repos = api_get(f"https://api.github.com/users/{USERNAME}/repos?per_page=100", token)
    totals = {}
    for r in repos:
        if r.get("fork") or r.get("private"):
            continue
        langs = api_get(r["languages_url"], token)
        for name, val in langs.items():
            totals[name] = totals.get(name, 0) + int(val)

    query = """
    query($login: String!) {
      user(login: $login) {
        contributionsCollection {
          contributionCalendar {
            totalContributions
            weeks {
              contributionDays {
                date
                contributionCount
                weekday
              }
            }
          }
        }
      }
    }
    """
    contrib = api_graphql(query, {"login": USERNAME}, token)
    return totals, contrib


def normalize_languages(raw_totals):
    total_bytes = sum(raw_totals.values())
    if total_bytes <= 0:
        return []
    major = []
    other = 0
    for name, val in sorted(raw_totals.items(), key=lambda kv: -kv[1]):
        pct = (val / total_bytes) * 100.0
        # Keep top meaningful languages; collapse tiny/shader noise into Other
        if name in ("C#", "C++", "JavaScript", "TSQL", "HTML", "CSS") and pct >= 2.5:
            major.append((name, pct))
        else:
            other += val
    if other > 0:
        major.append(("Other", (other / total_bytes) * 100.0))
    return major


def level_for(count):
    if count <= 0:
        return 0
    if count <= 2:
        return 1
    if count <= 4:
        return 2
    if count <= 7:
        return 3
    return 4


def esc(s):
    return html.escape(str(s), quote=True)


def render_svg(lang, theme_name, lang_items, weeks, total_contrib, updated_str):
    t = THEMES[theme_name]
    uid = f"act-{lang}-{theme_name}"
    if lang == "ru":
        left_title = "Языки в публичных репозиториях"
        right_title = "Активность"
        total_label = f"вкладов: {total_contrib} · 12 мес."
        updated_label = f"обновлено {updated_str}"
        less_lbl, more_lbl = "меньше", "больше"
    else:
        left_title = "Public Repository Languages"
        right_title = "Activity"
        total_label = f"{total_contrib} contributions · 12m"
        updated_label = f"updated {updated_str}"
        less_lbl, more_lbl = "less", "more"

    # Left panel: stacked bar (x=28..408, w=380)
    bar_x, bar_y, bar_w, bar_h = 28, 56, 380, 10
    bar_segments = []
    cur_x = bar_x
    for idx, (name, pct) in enumerate(lang_items):
        seg_w = (pct / 100.0) * bar_w
        if idx == len(lang_items) - 1:
            seg_w = max(0.0, (bar_x + bar_w) - cur_x)
        color = t["langs"].get(name, t["langs"]["Other"])
        bar_segments.append(
            f'<rect x="{cur_x:.2f}" y="{bar_y}" width="{seg_w:.2f}" height="{bar_h}" fill="{color}"/>'
        )
        cur_x += seg_w

    # 3-column legend neatly positioned below bar
    legend_svgs = []
    for i, (name, pct) in enumerate(lang_items):
        col = i % 3
        row = i // 3
        lx = 28 + col * 130
        ly = 88 + row * 22
        color = t["langs"].get(name, t["langs"]["Other"])
        disp_name = "T-SQL" if name == "TSQL" else ("Другое" if (name == "Other" and lang == "ru") else name)
        legend_svgs.append(
            f'<circle cx="{lx + 4}" cy="{ly - 4}" r="4" fill="{color}"/>'
            f'<text x="{lx + 14}" y="{ly}" font-family="{SANS}" font-size="11.5" font-weight="500" fill="{t["text"]}">{esc(disp_name)}'
            f'<tspan fill="{t["muted"]}" font-weight="400" dx="5">{pct:.1f}%</tspan></text>'
        )

    # Right panel: last 24 weeks compact violet heatmap (cell 10, gap 4 -> 24*14-4 = 332px)
    recent = weeks[-24:] if len(weeks) >= 24 else weeks
    grid_x = 480
    grid_y = 48
    cell = 10
    gap = 4
    heat_svgs = []
    for wi, w in enumerate(recent):
        for day in w.get("contributionDays", []):
            wd = int(day.get("weekday", 0))
            cnt = int(day.get("contributionCount", 0))
            lvl = level_for(cnt)
            cx = grid_x + wi * (cell + gap)
            cy = grid_y + wd * (cell + gap)
            heat_svgs.append(
                f'<rect x="{cx}" y="{cy}" width="{cell}" height="{cell}" rx="2.5" fill="{t["cells"][lvl]}">'
                f'<title>{esc(day.get("date", ""))}: {cnt}</title>'
                f'</rect>'
            )

    # Mini legend aligned flush right with heatmap edge (x=812)
    leg_y = 161
    mini_cells = []
    more_est = 38 if lang == "ru" else 28
    mc_x = 812 - more_est - 6 - 52  # 5 cells * 8 + 4 gaps * 3 = 52
    less_x = mc_x - 6
    for c in t["cells"]:
        mini_cells.append(f'<rect x="{mc_x}" y="{leg_y - 8}" width="8" height="8" rx="2" fill="{c}"/>')
        mc_x += 11

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="840" height="182" viewBox="0 0 840 182" role="img" aria-label="{esc(left_title)} &amp; {esc(right_title)}">
  <defs>
    <clipPath id="{uid}-clip">
      <rect x="0.5" y="0.5" width="839" height="181" rx="12"/>
    </clipPath>
    <clipPath id="{uid}-bar">
      <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="5"/>
    </clipPath>
  </defs>

  <g clip-path="url(#{uid}-clip)">
    <rect width="840" height="182" fill="{t['card_bg']}"/>

    <!-- Left: Languages -->
    <text x="28" y="34" font-family="{SANS}" font-size="13.5" font-weight="600" fill="{t['text']}">{esc(left_title)}</text>
    <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="5" fill="{t['bar_bg']}"/>
    <g clip-path="url(#{uid}-bar)">
      {"".join(bar_segments)}
    </g>
    {"".join(legend_svgs)}
    <text x="28" y="162" font-family="{MONO}" font-size="10.2" fill="{t['muted']}">{esc(updated_label)}</text>

    <!-- Vertical divider -->
    <line x1="444" y1="22" x2="444" y2="160" stroke="{t['divider']}" stroke-width="1" stroke-opacity="0.8"/>

    <!-- Right: 24-week violet heatmap -->
    <text x="480" y="34" font-family="{SANS}" font-size="13.5" font-weight="600" fill="{t['text']}">{esc(right_title)}</text>
    <text x="812" y="34" font-family="{MONO}" font-size="10.8" fill="{t['muted']}" text-anchor="end">{esc(total_label)}</text>
    {"".join(heat_svgs)}
    <text x="{less_x}" y="{leg_y}" font-family="{MONO}" font-size="9.5" fill="{t['muted']}" text-anchor="end">{esc(less_lbl)}</text>
    {"".join(mini_cells)}
    <text x="812" y="{leg_y}" font-family="{MONO}" font-size="9.5" fill="{t['muted']}" text-anchor="end">{esc(more_lbl)}</text>
  </g>

  <rect x="0.5" y="0.5" width="839" height="181" rx="12" fill="none" stroke="{t['border']}" stroke-width="1"/>
</svg>'''


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-dir", default="assets")
    parser.add_argument("--langs", help="Optional local JSON file with language byte totals")
    parser.add_argument("--contrib", help="Optional local JSON file with GraphQL contributions response")
    args = parser.parse_args()

    if args.langs and args.contrib:
        with open(args.langs, "r", encoding="utf-8-sig") as f:
            raw_langs = json.load(f)
        with open(args.contrib, "r", encoding="utf-8-sig") as f:
            contrib_json = json.load(f)
    else:
        token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
        if not token:
            raise SystemExit("GITHUB_TOKEN is required when --langs/--contrib are not provided.")
        raw_langs, contrib_json = fetch_live_data(token)

    cal = contrib_json["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    weeks = cal["weeks"]
    total_contrib = int(cal["totalContributions"])
    lang_items = normalize_languages(raw_langs)
    updated_str = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")

    os.makedirs(args.out_dir, exist_ok=True)
    for lang in ("ru", "en"):
        for theme in ("dark", "light"):
            svg = render_svg(lang, theme, lang_items, weeks, total_contrib, updated_str)
            out_path = os.path.join(args.out_dir, f"activity-{lang}-{theme}.svg")
            with open(out_path, "w", encoding="utf-8") as f:
                f.write(svg)
            print("Wrote", out_path)


if __name__ == "__main__":
    main()
