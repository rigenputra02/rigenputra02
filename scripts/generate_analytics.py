import os
import json
from pathlib import Path
from urllib.request import Request, urlopen
from collections import Counter
from datetime import datetime, timezone
from html import escape

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets" / "statistics"

USERNAME = "rigenputra02"
TOKEN = os.getenv("GITHUB_TOKEN", "")

API = "https://api.github.com"

COLORS = {
    "Python": "#3572A5",
    "PHP": "#4F5D95",
    "JavaScript": "#F1E05A",
    "TypeScript": "#3178C6",
    "Java": "#B07219",
    "Dart": "#00B4AB",
    "HTML": "#E34C26",
    "CSS": "#563D7C",
    "Blade": "#F7523F",
    "Jupyter Notebook": "#DA5B0B",
    "Shell": "#89E051",
    "PowerShell": "#012456",
    "Dockerfile": "#384D54",
    "C": "#555555",
    "C++": "#F34B7D",
}


# ==========================================
# GITHUB API
# ==========================================


def github_api(endpoint):
    headers = {
        "User-Agent": "Rigen-Developer-Analytics",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }

    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"

    request = Request(f"{API}{endpoint}", headers=headers)

    with urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))


def get_repositories():
    repositories = []
    page = 1

    while True:
        batch = github_api(
            f"/users/{USERNAME}/repos" f"?per_page=100&page={page}" f"&type=owner"
        )

        if not batch:
            break

        repositories.extend(batch)

        if len(batch) < 100:
            break

        page += 1

    return repositories


# ==========================================
# STATISTICS COLLECTION
# ==========================================


def collect_statistics(user, repositories):
    owned = [repo for repo in repositories if not repo["fork"]]

    return {
        "Public Repositories": user["public_repos"],
        "Total Stars": sum(repo["stargazers_count"] for repo in owned),
        "Total Forks": sum(repo["forks_count"] for repo in owned),
        "Followers": user["followers"],
        "Following": user["following"],
        "Original Repositories": len(owned),
    }


def collect_languages(repositories):
    languages = Counter()

    for repo in repositories:

        if repo["fork"]:
            continue

        if repo["name"].lower() == USERNAME.lower():
            continue

        if repo["size"] == 0:
            continue

        print(f"[INFO] Analyzing {repo['name']}")

        data = github_api(f"/repos/{USERNAME}/" f"{repo['name']}/languages")

        languages.update(data)

    return languages


# ==========================================
# SVG TEMPLATE
# ==========================================


def svg_template(title, content, width=580, height=350):
    updated = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    return f"""<svg xmlns="http://www.w3.org/2000/svg"
        width="{width}"
        height="{height}"
        viewBox="0 0 {width} {height}"
        role="img"
        aria-label="{escape(title)}">

        <defs>
            <linearGradient id="background"
                x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stop-color="#161B22"/>
                <stop offset="100%" stop-color="#142E48"/>
            </linearGradient>
        </defs>

        <rect x="1" y="1"
            width="{width - 2}"
            height="{height - 2}"
            rx="14"
            fill="url(#background)"
            stroke="#30363D"/>

        <rect x="1" y="20"
            width="5"
            height="{height - 40}"
            rx="2"
            fill="#1F6FEB"/>

        <g font-family="Segoe UI, Arial, sans-serif">

            <text x="28" y="40"
                font-size="24"
                font-weight="700"
                fill="#58A6FF">
                {escape(title)}
            </text>

            <path d="M28 58H{width - 28}"
                stroke="#30363D"/>

            {content}

            <path d="M28 {height - 45}H{width - 28}"
                stroke="#30363D"/>

            <text x="28" y="{height - 24}"
                font-size="12"
                fill="#8B949E">
                Updated: {updated}
            </text>

            <text x="{width - 28}" y="{height - 24}"
                text-anchor="end"
                font-size="12"
                fill="#8B949E">
                GitHub REST API
            </text>

        </g>
    </svg>"""


# ==========================================
# STATISTICS CARD
# ==========================================


def generate_stats_card(stats):
    rows = []

    for index, (label, value) in enumerate(stats.items()):
        y = 92 + index * 37

        rows.append(f"""
            <circle cx="35" cy="{y - 6}"
                r="4" fill="#58A6FF"/>

            <text x="52" y="{y}"
                font-size="19"
                fill="#C9D1D9">
                {escape(label)}
            </text>

            <text x="550" y="{y}"
                text-anchor="end"
                font-size="21"
                font-weight="600"
                fill="#58A6FF">
                {value:,}
            </text>
        """)

    return svg_template("GitHub Overview", "\n".join(rows))


# ==========================================
# LANGUAGE CARD
# ==========================================


def generate_languages_card(languages):
    total = sum(languages.values())

    if total == 0:
        return svg_template(
            "Most Used Languages",
            '<text x="28" y="100" fill="#8B949E">'
            "No language data available"
            "</text>",
        )

    top_languages = languages.most_common(6)

    remaining = total - sum(size for _, size in top_languages)

    if remaining > 0:
        top_languages.append(("Other", remaining))

    rows = []

    for index, (language, size) in enumerate(top_languages):
        percentage = size / total * 100
        color = COLORS.get(language, "#58A6FF")

        y = 85 + index * 30
        bar_width = 520 * percentage / 100

        rows.append(f"""
            <text x="28" y="{y}"
                font-size="15"
                fill="#C9D1D9">
                {escape(language)}
            </text>

            <text x="550" y="{y}"
                text-anchor="end"
                font-size="14"
                fill="#8B949E">
                {percentage:.1f}%
            </text>

            <rect x="28" y="{y + 8}"
                width="520" height="6"
                rx="3" fill="#30363D"/>

            <rect x="28" y="{y + 8}"
                width="{bar_width:.2f}"
                height="6"
                rx="3" fill="{color}"/>
        """)

    return svg_template("Most Used Languages", "\n".join(rows))


# ==========================================
# MAIN
# ==========================================


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)

    print("[INFO] Fetching GitHub profile...")

    user = github_api(f"/users/{USERNAME}")
    repositories = get_repositories()

    print(f"[INFO] Repositories: {len(repositories)}")

    stats = collect_statistics(user, repositories)
    languages = collect_languages(repositories)

    stats_svg = generate_stats_card(stats)
    languages_svg = generate_languages_card(languages)

    stats_path = OUTPUT / "github-stats.svg"
    languages_path = OUTPUT / "top-languages.svg"

    stats_path.write_text(stats_svg, encoding="utf-8")
    languages_path.write_text(languages_svg, encoding="utf-8")

    print("[PASS] github-stats.svg")
    print("[PASS] top-languages.svg")
    print("[SUCCESS] Analytics generated successfully.")


if __name__ == "__main__":
    main()
