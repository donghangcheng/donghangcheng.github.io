#!/usr/bin/env python3
"""Build the public GitHub Pages site using only the Python standard library."""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = json.loads((ROOT / 'site.json').read_text())
PAGES = [('/', 'Homepage'), ('/publications/', 'Publications'),
         ('/awards/', 'Awards'), ('/academic-activities/', 'Academic Activities'),
         ('/selected-projects/', 'Interests & Projects')]


def e(value):
    return escape(str(value), quote=True)


def publication(p):
    # Bibliographic metadata only. No manuscript, abstract, or private research assets.
    authors = ', '.join(f'<strong class="self-author">{e(a)}</strong>'
                        if a == DATA['name'] else e(a) for a in p['authors'])
    doi = (f'<a href="https://doi.org/{e(p["doi"])}">Publisher / DOI</a>'
           if p.get('doi') else '')
    source = f'<a href="{e(p["source"])}">{e(p["source_label"])}</a>'
    links = ' · '.join(x for x in [doi, source] if x)
    return f'''<article class="publication">
      <h3>{e(p['title'])}</h3>
      <p class="authors">{authors}.</p>
      <p class="venue"><em>{e(p['venue'])}</em>, {e(p['year'])}.</p>
      <p class="pub-status">{e(p['status'])}</p>
      <p class="publication-links">{links}</p>
    </article>'''


def empty_entries(entries):
    if not entries:
        return '<div class="empty-state"><p>No entries yet.</p></div>'
    return '<ul>' + ''.join(f'<li>{e(x)}</li>' for x in entries) + '</ul>'


def body(path):
    if path == '/':
        return f'''<h1>About Me</h1>
        <div class="introduction"><p>I am an incoming Ph.D. student at
        <a href="https://www.sjtu.edu.cn/">Shanghai Jiao Tong University</a> (SJTU),
        advised by <a href="{e(DATA['advisor']['url'])}">{e(DATA['advisor']['name'])}</a>.</p>
        <p>You can reach me at <a href="mailto:{e(DATA['email'])}">{e(DATA['email'])}</a>.</p></div>
        <section aria-labelledby="recent-publications"><div class="section-heading">
        <h2 id="recent-publications">Publications</h2><a href="/publications/">View all publications</a></div>
        {''.join(publication(p) for p in DATA['publications'])}</section>'''
    if path == '/publications/':
        sections = []
        for year in sorted({p['year'] for p in DATA['publications']}, reverse=True):
            sections.append(f'<section aria-labelledby="year-{year}"><h2 id="year-{year}">{year}</h2>' +
                            ''.join(publication(p) for p in DATA['publications'] if p['year'] == year) + '</section>')
        return '<h1>Publications</h1><p class="page-note">Published and publicly announced accepted papers.</p>' + ''.join(sections)
    if path == '/awards/':
        return '<h1>Awards</h1>' + empty_entries(DATA['awards'])
    if path == '/academic-activities/':
        return '<h1>Academic Activities</h1>' + empty_entries(DATA['activities'])
    if path == '/selected-projects/':
        return '<h1>Interests &amp; Projects</h1><section><h2>Research Interests</h2>' + empty_entries(DATA['interests']) + '</section><section><h2>Projects</h2>' + empty_entries(DATA['projects']) + '</section>'
    return '<h1>Page not found</h1><p>The page you are looking for could not be found.</p><p><a href="/">Return to the homepage</a></p>'


def render(path, title):
    nav = ''.join(f'<li><a href="{url}"' + (' aria-current="page"' if url == path else '') + f'>{e(label)}</a></li>' for url, label in PAGES[1:])
    canonical = DATA['url'] + path
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)} | {e(DATA['name'])}</title>
  <meta name="description" content="Hangcheng Dong — Incoming Ph.D. Student at Shanghai Jiao Tong University, advised by Prof. Zhuoran Song.">
  <link rel="canonical" href="{e(canonical)}">
  <link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="/style.css">
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
  <header class="masthead"><div class="masthead-inner">
    <a class="site-title" href="/"{(' aria-current="page"' if path == '/' else '')}>Hangcheng Dong<span class="site-title-suffix">’s Homepage</span></a>
    <nav aria-label="Main navigation"><ul>{nav}</ul></nav>
  </div></header>
  <div class="page-layout">
    <aside class="author-profile" aria-label="About Hangcheng Dong">
      <div class="monogram" aria-hidden="true">HD</div>
      <div class="author-details"><h2 class="author-name"><a href="/">Hangcheng Dong</a></h2>
      <p class="author-position">Incoming Ph.D. Student</p>
      <p class="author-affiliation">Shanghai Jiao Tong University</p>
      <p class="author-advisor">Advisor<br><a href="{e(DATA['advisor']['url'])}">{e(DATA['advisor']['name'])}</a></p>
      <ul class="author-links">
        <li><a href="mailto:{e(DATA['email'])}"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="1"/><path d="m3 6 9 7 9-7"/></svg><span>{e(DATA['email'])}</span></a></li>
        <li><a href="{e(DATA['github'])}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m8 6-6 6 6 6m8-12 6 6-6 6m-3-15-2 18"/></svg><span>GitHub</span></a></li>
      </ul></div>
    </aside>
    <main id="main" tabindex="-1">{body(path)}</main>
  </div>
  <footer class="site-footer"><div><span>© 2026 Hangcheng Dong</span><span>Last updated: {e(DATA['updated'])}</span></div></footer>
</body>
</html>
'''


def main():
    for path, title in PAGES:
        dest = ROOT / path.strip('/') / 'index.html'
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(render(path, title))
    (ROOT / '404.html').write_text(render('/404.html', 'Page not found'))
    (ROOT / '.nojekyll').touch()
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sitemap += ''.join(f'  <url><loc>{e(DATA["url"] + path)}</loc></url>\n' for path, _ in PAGES)
    (ROOT / 'sitemap.xml').write_text(sitemap + '</urlset>\n')
    print('Built 5 pages, a 404 page, and sitemap.xml.')


if __name__ == '__main__':
    main()
