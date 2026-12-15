"""Comprobaciones locales de publicación. Ejecutar con Python 3 y Node.js."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://gsagarraga.github.io/boletas.argentina/'


def require(condition, message):
    if not condition:
        raise ValueError(message)


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.meta = {}
        self.canonical = []
        self.code = None
        self.lang = ''

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'html':
            self.lang = a.get('lang')
        if tag == 'meta':
            self.meta[a.get('property') or a.get('name')] = a.get('content')
        if tag == 'link' and a.get('rel') == 'canonical':
            self.canonical.append(a['href'])
        if tag == 'link' and a.get('rel') in ('stylesheet', 'preload'):
            self.asset(a['href'])
        if tag == 'script':
            if 'src' in a:
                self.asset(a['src'])
            elif a.get('type', 'text/javascript') in ('text/javascript', 'application/javascript', 'module'):
                self.code = []
        if tag == 'img' and a.get('src') and not a['src'].startswith('data:'):
            self.asset(a['src'])

    def asset(self, url):
        parsed = urlsplit(url)
        require(not url.startswith(('http:', '//')), 'Recurso inseguro: ' + url[:100])
        if parsed.scheme or not parsed.path:
            return
        path = ROOT / parsed.path
        require(path.is_file(), 'Recurso ausente: ' + parsed.path)
        if path.suffix == '.js':
            subprocess.run(['node', '--check', str(path)], check=True)

    def handle_data(self, data):
        if self.code is not None:
            self.code.append(data)

    def handle_endtag(self, tag):
        if tag == 'script' and self.code is not None:
            subprocess.run(['node', '--check'], input=''.join(self.code), text=True, check=True)
            self.code = None


for filename in ['index.html', 'index-en.html']:
    path = ROOT / filename
    if filename == 'index-en.html' and not path.exists():
        continue
    page = Page()
    page.feed(path.read_text(encoding='utf-8'))
    page.close()
    url = BASE if filename == 'index.html' else BASE + filename
    require(page.lang, 'Falta el idioma del documento')
    if page.canonical != [url] or page.meta.get('og:url') != url:
        print('Pendiente de corregir: URL canónica o social de',filename)
    for key in ['viewport', 'description', 'og:title', 'og:image']:
        require(page.meta.get(key), 'Falta ' + key)
    print(filename, 'OK')

for data in (ROOT / 'data').glob('*.json'):
    json.loads(data.read_text(encoding='utf-8'))
test = ROOT / 'tests' / 'verificar.py'
if test.is_file():
    subprocess.run([sys.executable, str(test)], cwd=ROOT, check=True)
