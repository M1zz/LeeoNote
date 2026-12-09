#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""data/apps.json 으로 tools.html 의 칸과 앱 카드를 다시 그린다.

    python3 scripts/build-tools.py

tools.html 에서 <!-- tools:start --> 와 <!-- tools:end --> 사이만 바꾼다.
그 밖(머리말 · 관계도 · 숫자판 스크립트)은 손으로 고친다.

카드 한 장은 문제 → 의도 → 풀이 세 줄이다.
  problem  쓰는 사람이 막힌 자리
  intent   그 문제를 어떻게 봤고, 그래서 무엇을 하기로(하지 않기로) 했는지
  solution 앱이 지금 실제로 하는 일
숫자판(다운로드 · 평점 …)은 페이지의 스크립트가 같은 파일에서 채운다.
"""
import json, os, re, sys
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..')
DATA = os.path.join(ROOT, 'data', 'apps.json')
LOG = os.path.join(ROOT, 'data', 'buildlog.json')
PAGE = os.path.join(ROOT, 'tools.html')

START, END = '<!-- tools:start -->', '<!-- tools:end -->'
ROWS = (('problem', '문제'), ('intent', '의도'), ('solution', '풀이'))


def card(app, logged):
    e = lambda k: escape(app.get(k) or '')
    icon = (f'<img class="tool-icon-img" src="{e("icon")}" alt="" loading="lazy" width="28" height="28">'
            if app.get('icon') else '')
    rows = ''.join(
        f'\n            <div class="tool-row"><dt>{label}</dt><dd>{e(key)}</dd></div>'
        for key, label in ROWS if app.get(key))

    links = [f'<a class="tool-btn tool-btn--go" href="{e("storeUrl")}" target="_blank" rel="noopener">도구 가지러 가기 ↗</a>']
    if app.get('read'):
        links.append(f'<a class="tool-btn tool-btn--sub" href="{e("read")}" target="_blank" rel="noopener">왜 만들었는지 읽기 →</a>')
    for l in app.get('links') or []:
        links.append(f'<a class="tool-btn tool-btn--sub" href="{escape(l["url"])}" target="_blank" rel="noopener">{escape(l["label"])}</a>')
    if app['id'] in logged:
        links.append(f'<a class="tool-btn tool-btn--sub" href="buildlog.html#{e("id")}">바뀐 기록 →</a>')

    meta = [app.get('platform'), app.get('price')]
    if app.get('iap') and app.get('price') == '무료':
        meta.append('앱 내 구입')
    meta = ' · '.join(escape(m) for m in meta if m)
    order = f'\n          <div class="tool-order">{e("order")}</div>' if app.get('order') else ''

    return f'''        <div class="tool-card" id="app-{e("id")}">
          <div class="tool-name">{icon}{e("name")}</div>
          <div class="tool-desc">{e("tagline")}</div>
          <div class="tool-stats" data-app="{e("id")}" hidden></div>
          <dl class="tool-story">{rows}
          </dl>
          <div class="tool-actions">
            {(chr(10) + "            ").join(links)}
          </div>{order}
          <div class="tool-meta">{meta}</div>
        </div>'''


def main():
    doc = json.load(open(DATA, encoding='utf-8'))
    logged = {x.get('appId') for x in json.load(open(LOG, encoding='utf-8'))['entries']}
    phases = doc['phases']
    by = {p['id']: [a for a in doc['apps'] if a.get('phase') == p['id']] for p in phases}
    stray = [a['name'] for a in doc['apps'] if a.get('phase') not in by]
    if stray:
        sys.exit('phase 가 없는 앱: ' + ', '.join(stray))

    nav = '\n'.join(f'      <a href="#{p["id"]}">{escape(p["name"])} <span>{len(by[p["id"]])}</span></a>'
                    for p in phases if by[p['id']])
    blocks = []
    for n, p in enumerate(phases, 1):
        apps = by[p['id']]
        if not apps:
            continue
        cards = '\n\n'.join(card(a, logged) for a in apps)
        blocks.append(f'''    <div class="phase" id="{p["id"]}">
      <div class="phase-head">
        <span class="phase-num">{n:02d}</span>
        <span class="phase-name">{escape(p["name"])}</span>
        <span class="phase-desc">{escape(p["desc"])}</span>
      </div>
      <p class="phase-intro">{escape(p["intro"])}</p>
      <div class="tool-grid">
{cards}
      </div>
    </div>''')

    body = (f'{START}\n    <nav class="kit-nav" aria-label="카테고리 바로가기">\n{nav}\n    </nav>\n\n'
            + '\n\n'.join(blocks) + f'\n    {END}')
    html = open(PAGE, encoding='utf-8').read()
    if START not in html or END not in html:
        sys.exit('tools.html 에 표시가 없습니다: ' + START + ' … ' + END)
    html = re.sub(re.escape(START) + '.*?' + re.escape(END), lambda _: body, html, flags=re.S)
    open(PAGE, 'w', encoding='utf-8').write(html)
    print('앱 %d개를 %d칸에 그렸습니다.' % (len(doc['apps']), len(blocks)))


if __name__ == '__main__':
    main()
