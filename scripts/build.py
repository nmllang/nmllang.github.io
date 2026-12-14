#!/usr/bin/env python3
from __future__ import annotations

import sys
import shutil
from pathlib import Path

import markdown
from jinja2 import Environment, FileSystemLoader

BASE_URL = "https://nml-lang.org"
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'site-kit/scripts'))
from build_site_meta import pages, build_meta


def build_site(root: Path) -> Path:
    content = root / 'content'
    dist = root / 'dist'
    sources = {meta['canonical']: (path, meta) for path, meta in pages(root, 'content')}
    template = Environment(loader=FileSystemLoader([root/'templates', Path(__file__).resolve().parents[1]/'templates']),
                           autoescape=True).get_template('base.html')
    rendered = {}
    for url, (path, meta) in sources.items():
        en = url.startswith('/en/')
        zh_url = url[3:] if en else url
        en_url = '/en' + zh_url
        mirror = zh_url if en else en_url
        if meta.get('translation') is not False:
            if mirror not in sources or sources[mirror][1]['id'] != meta['id']:
                raise ValueError(f'{path}: missing or mismatched translation {mirror}')
        else:
            mirror = None
        body = markdown.markdown(path.read_text('utf8').split('---', 2)[2], extensions=['fenced_code','tables'])
        rendered[url] = template.render(body=body, base_url=BASE_URL, lang='en' if en else 'zh',
                                       meta=meta, mirror=mirror, zh_url=zh_url, en_url=en_url)
    if '/' not in rendered or '/en/' not in rendered:
        raise ValueError('Both home pages are required')
    if dist.exists():
        shutil.rmtree(dist)
    for url, html in rendered.items():
        out = dist / url.strip('/') / 'index.html'
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, 'utf8')
    shutil.copy2(content / 'CNAME', dist / 'CNAME')
    for folder in ['css', 'js', 'icons']:
        src = root / 'site-kit/assets' / folder
        if src.is_dir():
            shutil.copytree(src, dist / 'assets' / folder)
    build_meta(root, BASE_URL, 'dist')
    return dist


if __name__ == '__main__':
    print('build: wrote', build_site(Path.cwd()))
