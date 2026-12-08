"""Regenerates sitemap.xml from the .html pages in this directory.

Run after adding, removing or editing a page:
    python generate_sitemap.py
"""
import datetime
import pathlib

BASE_URL = "https://inceptionanisha.github.io/knowledge-bot/"
SITE_ROOT = pathlib.Path(__file__).parent
HOME_PAGE = "index.html"

def page_url(html_file):
    if html_file.name == HOME_PAGE:
        return BASE_URL
    return BASE_URL + html_file.name

def page_lastmod(html_file):
    return datetime.date.fromtimestamp(html_file.stat().st_mtime).isoformat()

def main():
    pages = sorted(SITE_ROOT.glob("*.html"))
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for page in pages:
        lines.append("  <url>")
        lines.append(f"    <loc>{page_url(page)}</loc>")
        lines.append(f"    <lastmod>{page_lastmod(page)}</lastmod>")
        lines.append("  </url>")
    lines.append("</urlset>")
    (SITE_ROOT / "sitemap.xml").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote sitemap.xml with {len(pages)} URL(s).")

if __name__ == "__main__":
    main()
