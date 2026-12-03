#!/usr/bin/env python3
"""Check generated pages, navigation, local assets, and public-content boundaries."""
import json
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent
ERRORS = []


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.path, self.links, self.ids, self.current = path, [], [], []
        self.h1 = 0
        self.viewport = False
        self.canonical = None
        self.redirect = None

    def handle_starttag(self, tag, pairs):
        attrs = dict(pairs)
        if 'id' in attrs:
            self.ids.append(attrs['id'])
        if tag == 'h1':
            self.h1 += 1
        if tag == 'meta' and attrs.get('name') == 'viewport':
            self.viewport = True
        if tag == 'meta' and attrs.get('http-equiv') == 'refresh':
            self.redirect = attrs.get('content')
        if tag == 'link' and attrs.get('rel') == 'canonical':
            self.canonical = attrs.get('href')
        if tag == 'a' and attrs.get('aria-current') == 'page':
            self.current.append(attrs.get('href'))
        for name in ['href', 'src']:
            if name in attrs:
                self.links.append(attrs[name])


def check():
    data = json.loads((ROOT / 'site.json').read_text())
    legacy = {'publications': 'publications', 'awards': 'news', 'academic-activities': 'academic-activities', 'selected-projects': 'research-interests'}
    pages = {}
    for path in ROOT.rglob('*.html'):
        if '.git' in path.parts or 'artifacts' in path.parts:
            continue
        page = Page(path)
        page.feed(path.read_text())
        pages[path.resolve()] = page
        if page.h1 != 1 or not page.viewport:
            ERRORS.append(f'{path}: expected one h1 and a viewport tag')
        if len(page.ids) != len(set(page.ids)):
            ERRORS.append(f'{path}: duplicate element IDs')
        route = '/' + str(path.relative_to(ROOT)).removesuffix('index.html')
        expected_canonical = data['url'] + (route if route == '/404.html' else '/')
        if page.canonical != expected_canonical:
            ERRORS.append(f'{path}: incorrect canonical URL')
        if route == '/' and page.current != ['/']:
            ERRORS.append(f'{path}: incorrect active navigation')
        if route not in ('/', '/404.html') and page.redirect != '0;url=/#' + legacy[route.strip('/')]:
            ERRORS.append(f'{path}: incorrect legacy redirect')
        if 'Teaching' in path.read_text():
            ERRORS.append(f'{path}: unwanted Teaching content')

    for path, page in pages.items():
        for link in page.links:
            url = urlsplit(link)
            if url.scheme or url.netloc:
                if url.scheme not in ('https', 'mailto'):
                    ERRORS.append(f'{path}: unexpected URL scheme: {link}')
                continue
            target = ROOT / unquote(url.path).lstrip('/') if url.path.startswith('/') else path.parent / unquote(url.path)
            if not url.path:
                target = path
            if target.is_dir():
                target /= 'index.html'
            if not target.exists():
                ERRORS.append(f'{path}: broken local link {link}')
            if url.fragment and target.resolve() in pages and url.fragment not in pages[target.resolve()].ids:
                ERRORS.append(f'{path}: missing anchor {link}')

    for p in data['publications']:
        if p.get('pdf') or not p.get('source') or not p.get('verified'):
            ERRORS.append('Publication needs a public source and must not link a draft')
        if p['status'] not in ('Accepted', 'Published online', 'Published'):
            ERRORS.append('Unrecognized publication status')
    home = (ROOT / 'index.html').read_text()
    for section in ['publications', 'news', 'academic-activities', 'research-interests']:
        if f'id="{section}"' not in home:
            ERRORS.append('Missing homepage section: ' + section)
    if 'Awards' in home or 'Projects' in home:
        ERRORS.append('Removed Awards or Projects content is present')
    if 'Published and publicly announced accepted' in home:
        ERRORS.append('Removed publication subtitle is present')
    if home.count('class="venue-rank"') != len(data['publications']):
        ERRORS.append('Missing venue ranking')
    if len(data['publications']) != 3:
        ERRORS.append('Expected three confirmed publications')
    private_assets = [p for p in ROOT.rglob('*') if p.is_file() and p.suffix.lower() in ('.pdf', '.docx', '.tex', '.pptx') and '.git' not in p.parts]
    if private_assets:
        ERRORS.append('Unexpected manuscript or document assets')
    if len(pages) != 6:
        ERRORS.append(f'Expected homepage, four redirects and 404, found {len(pages)}')
    if ERRORS:
        print('\n'.join(ERRORS))
        sys.exit(1)
    print(f'PASS: {len(pages)} HTML pages; all local links, assets, anchors, canonical URLs, active navigation, and content boundaries.')


if __name__ == '__main__':
    check()
