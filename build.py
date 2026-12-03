#!/usr/bin/env python3
"""Build the public GitHub Pages site using only the Python standard library."""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = json.loads((ROOT / 'site.json').read_text())
SECTIONS = [('publications', 'Publications'), ('news', 'News'),
            ('academic-activities', 'Academic Activities'),
            ('research-interests', 'Research Interests')]
LEGACY_ROUTES = {'publications': 'publications', 'awards': 'news',
                 'academic-activities': 'academic-activities',
                 'selected-projects': 'research-interests'}


def e(value):
    return escape(str(value), quote=True)


def publication(p):
    # Bibliographic metadata only. No manuscript, abstract, or private research assets.
    def author(name):
        text = f'<strong class="self-author">{e(name)}</strong>' if name == DATA['name'] else e(name)
        if name in p.get('equal_contributors', []):
            text += '<sup class="author-mark" title="Equal contribution" aria-label="equal contribution">=</sup>'
        if name in p.get('corresponding_authors', []):
            text += '<sup class="author-mark" title="Corresponding author" aria-label="corresponding author">*</sup>'
        return '<span class="author">' + text + '</span>'
    authors = ', '.join(author(a) for a in p['authors'])
    doi = (f'<a href="https://doi.org/{e(p["doi"])}">Publisher / DOI</a>'
           if p.get('doi') else '')
    source = f'<a href="{e(p["source"])}">{e(p["source_label"])}</a>'
    links = ' · '.join(x for x in [doi, source] if x)
    details = f", {e(p['volume'])}({e(p['issue'])}): {e(p['pages']).replace('-', '–')}" if p.get('volume') else ''
    ranking = f'<a class="venue-rank" href="{e(p["ccf_source"])}" title="CCF recommended venue classification">{e(p["ccf"])}</a>'
    return f'''<article class="publication" id="{e(p['id'])}">
      <h4>{e(p['title'])}</h4>
      <p class="authors">{authors}.</p>
      <p class="venue"><em>{e(p['venue'])}</em>{details}, {e(p['year'])}.</p>
      <p class="pub-status"><span>{e(p['status'])}</span>{ranking}</p>
      <p class="publication-links">{links}</p>
    </article>'''


def empty_entries(entries):
    if not entries:
        return '<div class="empty-state"><p>No entries yet.</p></div>'
    return '<ul>' + ''.join(f'<li>{e(x)}</li>' for x in entries) + '</ul>'


def section_heading(slug, label):
    return f'<h2 id="{e(slug)}" class="section-title" tabindex="-1">{e(label)}</h2>'


def body(path):
    if path != '/':
        return '<h1>Page not found</h1><p>The page you are looking for could not be found.</p><p><a href="/">Return to the homepage</a></p>'
    publications = []
    for year in sorted({p['year'] for p in DATA['publications']}, reverse=True):
        publications.append(f'<section aria-labelledby="year-{year}"><h3 id="year-{year}" class="publication-year">{year}</h3>' +
                            ''.join(publication(p) for p in DATA['publications'] if p['year'] == year) + '</section>')
    interests = '<ul class="interests-list">' + ''.join(
        f'<li><strong>{e(i["title"])}</strong><p>{e(i["description"])}</p></li>' for i in DATA['interests']) + '</ul>'
    news = []
    for item in DATA['news']:
        date = (f'<time datetime="{e(item["date"])}">{e(item["label"])}</time>'
                if item.get('date') else f'<span>{e(item["label"])}</span>')
        news.append(f'<li><div class="news-date">{date}</div><p><span aria-hidden="true">📄</span> {e(item["text"])} <a href="#{e(item["publication"])}">Details</a></p></li>')
    news_list = '<ul class="news-list">' + ''.join(news) + '</ul>'
    return f'''<h1>About Me</h1>
        <div class="introduction"><p>I am an incoming Ph.D. student at
        <a href="https://www.sjtu.edu.cn/">Shanghai Jiao Tong University</a> (SJTU),
        advised by <a href="{e(DATA['advisor']['url'])}">{e(DATA['advisor']['name'])}</a>.</p>
        <p>You can reach me at <a href="mailto:{e(DATA['email'])}">{e(DATA['email'])}</a>.</p></div>
        <section aria-labelledby="publications">
          {section_heading('publications', 'Publications')}
          <p class="author-legend"><sup>=</sup> Equal contribution. <sup>*</sup> Corresponding author.</p>
          {''.join(publications)}
        </section>
        <section aria-labelledby="news">{section_heading('news', 'News')}{news_list}</section>
        <section aria-labelledby="academic-activities">{section_heading('academic-activities', 'Academic Activities')}{empty_entries(DATA['activities'])}</section>
        <section aria-labelledby="research-interests">
          {section_heading('research-interests', 'Research Interests')}{interests}
        </section>'''


def render(path, title):
    prefix = '' if path == '/' else '/'
    nav = ''.join(f'<li><a href="{prefix}#{slug}">{e(label)}</a></li>' for slug, label in SECTIONS)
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
      <img class="author-photo" src="{e(DATA['photo'])}" alt="Hangcheng Dong" width="150" height="150">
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


def redirect(slug, label):
    target = f'/#{slug}'
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(label)} | {e(DATA['name'])}</title>
<link rel="canonical" href="{e(DATA['url'])}/">
<meta http-equiv="refresh" content="0;url={target}">
<link rel="stylesheet" href="/style.css"></head>
<body><main class="redirect-page"><h1>{e(label)}</h1>
<p><a href="{target}">Continue to {e(label)} on the homepage</a>.</p></main></body></html>
'''


def main():
    (ROOT / 'index.html').write_text(render('/', 'Homepage'))
    labels = dict(SECTIONS)
    for route, slug in LEGACY_ROUTES.items():
        dest = ROOT / route / 'index.html'
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(redirect(slug, labels[slug]))
    (ROOT / '404.html').write_text(render('/404.html', 'Page not found'))
    (ROOT / '.nojekyll').touch()
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sitemap += f'  <url><loc>{e(DATA["url"])}/</loc></url>\n'
    (ROOT / 'sitemap.xml').write_text(sitemap + '</urlset>\n')
    print('Built one homepage, four legacy redirects, a 404 page, and sitemap.xml.')


if __name__ == '__main__':
    main()
