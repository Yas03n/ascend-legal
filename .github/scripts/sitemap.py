"""Rebuild sitemap.xml with <lastmod> = the date of each page's last git commit.

Why: lastmod should change only when a page really changed. A file with
uncommitted edits gets today's date, so run this right before committing a page
change and commit sitemap.xml in the same commit:

    python3 .github/scripts/sitemap.py

To publish a new page, add it to PAGES. Never list 404.html or the Google
verification file. Lives under .github/ so GitHub Pages does not serve it.
"""
import datetime, pathlib, subprocess

ROOT = pathlib.Path(__file__).resolve().parents[2]
SITE = 'https://ascendfitness.ai'

# (file, url path, changefreq, priority). changefreq/priority are hints only.
PAGES = [
    ('index.html', '/', 'weekly', '1.0'),
    ('facts/index.html', '/facts/', 'monthly', '0.9'),
    ('blog/index.html', '/blog/', 'weekly', '0.8'),
    ('blog/how-to-start-working-out/index.html', '/blog/how-to-start-working-out/', 'monthly', '0.7'),
    ('blog/how-much-protein-do-you-need/index.html', '/blog/how-much-protein-do-you-need/', 'monthly', '0.7'),
    ('blog/eat-healthy-at-restaurants/index.html', '/blog/eat-healthy-at-restaurants/', 'monthly', '0.7'),
    ('restaurants/index.html', '/restaurants/', 'monthly', '0.7'),
    ('restaurants/chipotle/index.html', '/restaurants/chipotle/', 'monthly', '0.6'),
    ('restaurants/chick-fil-a/index.html', '/restaurants/chick-fil-a/', 'monthly', '0.6'),
    ('restaurants/in-n-out/index.html', '/restaurants/in-n-out/', 'monthly', '0.6'),
    # Week 2-3 pages: uncomment on the day each one is published.
    # ('best-app-for-eating-out/index.html', '/best-app-for-eating-out/', 'monthly', '0.8'),
    # ('cal-ai-alternative/index.html', '/cal-ai-alternative/', 'monthly', '0.8'),
    ('privacy.html', '/privacy.html', 'monthly', '0.3'),
    ('terms.html', '/terms.html', 'monthly', '0.3'),
    ('consumer-health-data.html', '/consumer-health-data.html', 'monthly', '0.3'),
    ('manage-subscription.html', '/manage-subscription.html', 'monthly', '0.3'),
    ('ar/privacy.html', '/ar/privacy.html', 'monthly', '0.2'),
    ('ar/terms.html', '/ar/terms.html', 'monthly', '0.2'),
    ('ar/consumer-health-data.html', '/ar/consumer-health-data.html', 'monthly', '0.2'),
]


def git(*args):
    return subprocess.run(['git', '-C', str(ROOT), *args], capture_output=True, text=True).stdout.strip()


def lastmod(path):
    if git('status', '--porcelain', '--', path):          # edited, not committed yet
        return datetime.date.today().isoformat()
    return git('log', '-1', '--format=%cs', '--', path) or datetime.date.today().isoformat()


def main():
    rows = []
    for path, url, freq, prio in PAGES:
        if not (ROOT / path).exists():
            raise SystemExit(f'missing page: {path}')
        rows.append(f'  <url><loc>{SITE}{url}</loc><lastmod>{lastmod(path)}</lastmod>'
                    f'<changefreq>{freq}</changefreq><priority>{prio}</priority></url>')
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + '\n'.join(rows) + '\n</urlset>\n')
    (ROOT / 'sitemap.xml').write_text(xml, encoding='utf-8')
    print(f'sitemap.xml: {len(rows)} urls')


if __name__ == '__main__':
    main()
