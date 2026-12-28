
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parents[1]
PROJECT_DIR = ROOT / "assets" / "projects"

PROJECTS = [
    {
        "slug": "xscraping-tool",
        "number": "01",
        "name": "X Scraping Tool",
        "category": "DATA COLLECTION",
        "description": [
            "Pengumpulan data media sosial X",
            "untuk kebutuhan analisis teks."
        ],
        "stack": "Python | Data Collection"
    },
    {
        "slug": "laravel-auth",
        "number": "02",
        "name": "Laravel Auth",
        "category": "BACKEND DEVELOPMENT",
        "description": [
            "Sistem autentikasi pengguna",
            "dan pengelolaan akun."
        ],
        "stack": "Laravel | PHP | MySQL | Docker"
    },
    {
        "slug": "wine-quality",
        "number": "03",
        "name": "Wine Quality",
        "category": "MACHINE LEARNING",
        "description": [
            "Klasifikasi kualitas anggur",
            "dan evaluasi algoritma ML."
        ],
        "stack": "Python | MLP | GBM | KNN"
    },
    {
        "slug": "ci4-email-auth",
        "number": "04",
        "name": "CI4 Email Auth",
        "category": "WEB DEVELOPMENT",
        "description": [
            "Registrasi, verifikasi email,",
            "dan pemulihan kata sandi."
        ],
        "stack": "CodeIgniter | PHP | MySQL"
    },
    {
        "slug": "flutter-odoo",
        "number": "05",
        "name": "Flutter & Odoo",
        "category": "MOBILE DEVELOPMENT",
        "description": [
            "Integrasi aplikasi mobile",
            "dengan sistem ERP Odoo."
        ],
        "stack": "Flutter | Dart | Odoo | API"
    },
    {
        "slug": "spk",
        "number": "06",
        "name": "SPK SAW & TOPSIS",
        "category": "DECISION SUPPORT SYSTEM",
        "description": [
            "Implementasi metode pengambilan",
            "keputusan multikriteria."
        ],
        "stack": "SAW | TOPSIS"
    },
    {
        "slug": "java-gui",
        "number": "07",
        "name": "Java GUI Application",
        "category": "DESKTOP DEVELOPMENT",
        "description": [
            "Pengembangan aplikasi desktop",
            "berbasis antarmuka grafis."
        ],
        "stack": "Java | GUI"
    }
]


def generate_card(project):
    name = escape(project["name"])
    category = escape(project["category"])
    number = escape(project["number"])
    stack = escape(project["stack"])

    description = "\n".join(
        f'<text x="28" y="{137 + i * 25}" '
        f'font-size="19" fill="#C9D1D9">'
        f'{escape(line)}</text>'
        for i, line in enumerate(project["description"])
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg"
    width="580" height="250"
    viewBox="0 0 580 250"
    role="img" aria-label="{name}">

    <defs>
        <linearGradient id="background"
            x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#161B22"/>
            <stop offset="100%" stop-color="#142E48"/>
        </linearGradient>
    </defs>

    <rect x="1" y="1"
          width="578" height="248"
          rx="14"
          fill="url(#background)"
          stroke="#30363D"/>

    <rect x="1" y="22"
          width="5" height="206"
          rx="2" fill="#1F6FEB"/>

    <g font-family="Segoe UI, Arial, sans-serif">

        <text x="28" y="38"
              font-size="13"
              letter-spacing="1.5"
              fill="#8B949E">
            {category}
        </text>

        <text x="550" y="45"
              text-anchor="end"
              font-family="Consolas, monospace"
              font-size="28"
              fill="#58A6FF">
            {number}
        </text>

        <text x="28" y="94"
              font-size="32"
              font-weight="700"
              fill="#58A6FF">
            {name}
        </text>

        {description}

        <path d="M28 188H552"
              stroke="#30363D"/>

        <text x="28" y="221"
              font-size="17"
              fill="#8B949E">
            {stack}
        </text>

    </g>
</svg>'''


def main():
    for project in PROJECTS:
        directory = PROJECT_DIR / project["slug"]
        directory.mkdir(parents=True, exist_ok=True)

        output = directory / "card.svg"
        output.write_text(
            generate_card(project),
            encoding="utf-8"
        )

        print(f"[PASS] {output.relative_to(ROOT)}")

    print(f"\nGenerated {len(PROJECTS)} project cards.")


if __name__ == "__main__":
    main()
