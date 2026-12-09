#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""data/apps.json 으로 도구 페이지와 앱 상세 페이지를 다시 그린다.

    python3 scripts/build-tools.py

만드는 것
  tools.html      <!-- map:start --> … 관계도(앱 로고),  <!-- tools:start --> … 칸마다 로고 타일
  apps/<id>.html  앱 하나의 이야기: 문제 → 의도 → 풀이, 숫자판, 이어진 앱, 같은 칸의 앱
  sitemap.xml     <!-- apps:start --> … 상세 페이지 주소

  problem  쓰는 사람이 막힌 자리
  intent   그 문제를 어떻게 봤고, 그래서 무엇을 하기로(하지 않기로) 했는지
  solution 앱이 지금 실제로 하는 일
숫자판(다운로드 · 평점 …)은 js/app-stats.js 가 같은 파일에서 채운다.
머리말 · 메뉴 · 바닥글은 tools.html 의 것을 그대로 가져다 쓴다.
"""
import json, os, re, sys
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
SITE = 'https://m1zz.github.io/LeeoNote/'
ROWS = (('problem', '문제'), ('intent', '의도'), ('solution', '풀이'))


def read(*p):
    return open(os.path.join(ROOT, *p), encoding='utf-8').read()


def write(text, *p):
    path = os.path.join(ROOT, *p)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(text)


def splice(html, name, body):
    start, end = f'<!-- {name}:start -->', f'<!-- {name}:end -->'
    if start not in html or end not in html:
        sys.exit(f'표시가 없습니다: {start} … {end}')
    return re.sub(re.escape(start) + '.*?' + re.escape(end),
                  lambda _: f'{start}\n{body}\n{end}', html, flags=re.S)


def big_icon(url, size=512):
    return re.sub(r'/\d+x\d+bb\.', f'/{size}x{size}bb.', url or '')


# ── 관계도 ──────────────────────────────────────────
def render_map(doc, by):
    COLX = {i: 80 + (i - 1) * 135 for i in range(1, 8)}
    ROWY = {1: 128, 2: 268, 3: 408}
    IC, HALF_W = 48, 44               # 로고 크기, 선이 닿는 가로 반폭
    TOP, BOTTOM = IC / 2 + 4, IC / 2 + 26   # 로고 위 · 이름 아래까지
    F = "font-family=\"'Noto Sans KR', sans-serif\""
    nodes, edges = doc['map']['nodes'], doc['map']['edges']
    pos = {i: (COLX[c], ROWY[r]) for i, (c, r) in nodes.items()}
    used = {c for c, _ in nodes.values()}

    out = ['''        <svg viewBox="0 0 960 470" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{aria}">
          <defs>
            <marker id="synArrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
              <path d="M0 0 L10 5 L0 10 z" fill="#0A0A0A"/>
            </marker>
            <marker id="synArrowSoft" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
              <path d="M0 0 L10 5 L0 10 z" fill="#6E6E6E"/>
            </marker>
            <clipPath id="synIcon" clipPathUnits="objectBoundingBox"><rect width="1" height="1" rx="0.23"/></clipPath>
          </defs>''']
    out.append(f'          <g {F} font-size="13.5" fill="#6E6E6E" text-anchor="middle">')
    for n, p in enumerate(doc['phases'], 1):
        dim = '' if n in used else ' fill="#BDBDBD"'
        out.append(f'            <text x="{COLX[n]}" y="58"{dim}>{n:02d} {escape(p["short"])}</text>')
    out.append('          </g>\n          <line x1="18" y1="76" x2="952" y2="76" stroke="#EAEAEA" stroke-width="1"/>')

    def label(x, y, text, w):
        return (f'          <rect x="{x - w / 2:.0f}" y="{y - 13:.0f}" width="{w}" height="19" fill="#FFFFFF"/>\n'
                f'          <text x="{x:.0f}" y="{y + 1:.0f}" {F} font-size="12.5" fill="#6E6E6E" text-anchor="middle">{escape(text)}</text>')

    for e in edges:
        (ax, ay), (bx, by_) = pos[e['from']], pos[e['to']]
        st = ('stroke="#6E6E6E" stroke-width="2.2" stroke-dasharray="7 6" marker-end="url(#synArrowSoft)"'
              if e['kind'] == 'from' else 'stroke="#0A0A0A" stroke-width="2.6" marker-end="url(#synArrow)"')
        w = 14 + 12.5 * len(e['label'])
        if ax == bx:
            y1, y2 = ay + BOTTOM + 4, by_ - TOP - 6
            out.append(f'          <line x1="{ax}" y1="{y1}" x2="{ax}" y2="{y2}" {st}/>')
            out.append(label(ax, (y1 + y2) / 2 + 4, e['label'], min(w, 128)))
        else:
            d = 1 if bx > ax else -1
            x1, x2 = ax + d * HALF_W, bx - d * (HALF_W + 6)
            out.append(f'          <line x1="{x1}" y1="{ay}" x2="{x2}" y2="{by_}" {st}/>')
            out.append(label((x1 + x2) / 2, ay - 14, e['label'], min(w, abs(x2 - x1) - 16)))

    for i, (x, y) in pos.items():
        a = by[i]
        out.append(f'''          <a href="apps/{escape(i)}.html">
            <rect x="{x - IC / 2 - 1}" y="{y - IC / 2 - 1}" width="{IC + 2}" height="{IC + 2}" rx="12" fill="#FFFFFF" stroke="#E2E2E2"/>
            <image href="{escape(a['icon'])}" x="{x - IC / 2}" y="{y - IC / 2}" width="{IC}" height="{IC}" clip-path="url(#synIcon)"/>
            <text class="syn-name" x="{x}" y="{y + IC / 2 + 20}" {F} font-size="14.5" font-weight="700" fill="#0A0A0A" text-anchor="middle">{escape(a['name'])}</text>
          </a>''')
    out.append('        </svg>')

    aria = '도구 관계도. ' + ' '.join(
        f'{by[e["from"]]["name"]}에서 {by[e["to"]]["name"]}로: {e["why"]}.' for e in edges)
    return '\n'.join(out).replace('{aria}', escape(aria))


# ── 도구 페이지의 칸과 타일 ──────────────────────────
def render_tiles(doc, groups):
    nav = '\n'.join(f'      <a href="#{p["id"]}">{escape(p["name"])} <span>{len(groups[p["id"]])}</span></a>'
                    for p in doc['phases'] if groups[p['id']])
    blocks = []
    for n, p in enumerate(doc['phases'], 1):
        apps = groups[p['id']]
        if not apps:
            continue
        tiles = '\n'.join(
            f'''        <a class="app-tile" href="apps/{escape(a["id"])}.html">
          <img src="{escape(a["icon"])}" alt="" loading="lazy" width="72" height="72">
          <span class="app-tile-name">{escape(a["name"])}</span>
          <span class="app-tile-line">{escape(a["tagline"])}</span>
        </a>''' for a in apps)
        blocks.append(f'''    <div class="phase" id="{p["id"]}">
      <div class="phase-head">
        <span class="phase-num">{n:02d}</span>
        <span class="phase-name">{escape(p["name"])}</span>
        <span class="phase-desc">{escape(p["desc"])}</span>
      </div>
      <p class="phase-intro">{escape(p["intro"])}</p>
      <div class="app-grid">
{tiles}
      </div>
    </div>''')
    return (f'    <nav class="kit-nav" aria-label="카테고리 바로가기">\n{nav}\n    </nav>\n\n'
            + '\n\n'.join(blocks))


# ── 상세 페이지 ──────────────────────────────────────
def shell(tools_html):
    """tools.html 의 머리 · 메뉴 · 바닥글을 한 단계 아래(apps/)에서 쓰도록 고친다."""
    def up(m):
        attr, url = m.group(1), m.group(2)
        if re.match(r'(https?:|mailto:|#|/|data:)', url):
            return m.group(0)
        return f'{attr}="../{url}"'
    fix = lambda t: re.sub(r'(href|src)="([^"]*)"', up, t)
    header = fix(re.search(r'<header class="topbar.*?</header>', tools_html, re.S).group(0))
    footer = fix(re.search(r'<footer.*?</footer>', tools_html, re.S).group(0))
    return header, footer


def render_detail(a, doc, by, groups, phase_no, logged, header, footer):
    e = lambda k: escape(a.get(k) or '')
    ph = next(p for p in doc['phases'] if p['id'] == a['phase'])
    rows = ''.join(f'\n        <div class="tool-row"><dt>{label}</dt><dd>{e(key)}</dd></div>'
                   for key, label in ROWS if a.get(key))

    links = [f'<a class="tool-btn tool-btn--go" href="{e("storeUrl")}" target="_blank" rel="noopener">App Store 에서 받기 ↗</a>']
    if a.get('read'):
        links.append(f'<a class="tool-btn tool-btn--sub" href="{e("read")}" target="_blank" rel="noopener">왜 만들었는지 읽기 →</a>')
    for l in a.get('links') or []:
        links.append(f'<a class="tool-btn tool-btn--sub" href="{escape(l["url"])}" target="_blank" rel="noopener">{escape(l["label"])}</a>')
    if a['id'] in logged:
        links.append(f'<a class="tool-btn tool-btn--sub" href="../buildlog.html#{e("id")}">바뀐 기록 →</a>')

    meta = [a.get('platform'), a.get('price')]
    if a.get('iap') and a.get('price') == '무료':
        meta.append('앱 내 구입')
    meta = ' · '.join(escape(m) for m in meta if m)
    order = f'\n      <p class="tool-order">{e("order")}</p>' if a.get('order') else ''

    tied = []
    for ed in doc['map']['edges']:
        if a['id'] in (ed['from'], ed['to']):
            other = by[ed['to'] if ed['from'] == a['id'] else ed['from']]
            arrow = '→' if ed['from'] == a['id'] else '←'
            tied.append(f'''        <li><a href="{escape(other["id"])}.html"><img src="{escape(other["icon"])}" alt="" loading="lazy">{arrow} {escape(other["name"])}</a> <span class="why">{escape(ed["why"])}</span></li>''')
    tied_html = (f'\n      <div class="app-section-k">이어진 앱</div>\n      <ul class="app-links">\n' + '\n'.join(tied) + '\n      </ul>') if tied else ''

    near = [o for o in groups[a['phase']] if o['id'] != a['id']]
    near_html = ''
    if near:
        near_html = (f'\n      <div class="app-section-k">같은 칸 · {phase_no:02d} {escape(ph["name"])}</div>\n      <div class="app-near">\n'
                     + '\n'.join(f'        <a href="{escape(o["id"])}.html"><img src="{escape(o["icon"])}" alt="" loading="lazy">{escape(o["name"])}</a>' for o in near)
                     + '\n      </div>')

    title = f'{a["name"]} · 리이오의 연습장'
    desc = f'{a["tagline"]}. {a.get("problem", "")}'
    url = f'{SITE}apps/{a["id"]}.html'
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{escape(big_icon(a.get("icon")))}">
<meta name="twitter:card" content="summary">
<link rel="canonical" href="{url}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../css/notebook.css">
<link rel="stylesheet" href="../css/app.css">
<link rel="preconnect" href="https://www.googletagmanager.com">
<script async src="../js/analytics.js"></script>
</head>
<body>
<!-- scripts/build-tools.py 가 data/apps.json 으로 만든 페이지입니다. 손으로 고치지 마세요. -->
{header}

<main>
  <section class="container page-head app-detail">
    <a class="app-back" href="../tools.html#{escape(a["phase"])}">← 도구 · {phase_no:02d} {escape(ph["name"])}</a>
    <div class="app-hero">
      <img src="{escape(big_icon(a.get("icon"), 256))}" alt="{e("name")} 아이콘" width="96" height="96">
      <div>
        <h1 class="page-title">{e("name")}</h1>
        <p class="page-sub">{e("tagline")}</p>
      </div>
    </div>
    <div class="tool-stats" data-app="{e("id")}" hidden></div>

    <dl class="tool-story">{rows}
    </dl>

    <div class="tool-actions">
      {(chr(10) + "      ").join(links)}
    </div>{order}
    <div class="tool-meta">{meta}</div>
{tied_html}{near_html}
  </section>
</main>

<script src="../js/app-stats.js"></script>

{footer}

</body>
</html>
'''


def main():
    doc = json.load(open(os.path.join(ROOT, 'data', 'apps.json'), encoding='utf-8'))
    logged = {x.get('appId') for x in json.load(open(os.path.join(ROOT, 'data', 'buildlog.json'), encoding='utf-8'))['entries']}
    by = {a['id']: a for a in doc['apps']}
    groups = {p['id']: [a for a in doc['apps'] if a.get('phase') == p['id']] for p in doc['phases']}
    stray = [a['name'] for a in doc['apps'] if a.get('phase') not in groups]
    if stray:
        sys.exit('phase 가 없는 앱: ' + ', '.join(stray))
    missing = [i for i in doc['map']['nodes'] if i not in by]
    if missing:
        sys.exit('관계도에 없는 앱: ' + ', '.join(missing))

    tools = read('tools.html')
    tools = splice(tools, 'map', render_map(doc, by))
    tools = splice(tools, 'tools', render_tiles(doc, groups))
    write(tools, 'tools.html')

    header, footer = shell(tools)
    phase_no = {p['id']: n for n, p in enumerate(doc['phases'], 1)}
    keep = set()
    for a in doc['apps']:
        write(render_detail(a, doc, by, groups, phase_no[a['phase']], logged, header, footer), 'apps', a['id'] + '.html')
        keep.add(a['id'] + '.html')
    gone = [f for f in os.listdir(os.path.join(ROOT, 'apps')) if f.endswith('.html') and f not in keep]
    for f in gone:                      # 목록에서 빠진 앱의 페이지는 지운다
        os.remove(os.path.join(ROOT, 'apps', f))

    urls = '\n'.join(f'  <url>\n    <loc>{SITE}apps/{a["id"]}.html</loc>\n    <priority>0.6</priority>\n    <changefreq>monthly</changefreq>\n  </url>'
                     for a in doc['apps'])
    write(splice(read('sitemap.xml'), 'apps', urls), 'sitemap.xml')

    print('도구 페이지 %d칸 · 상세 페이지 %d장%s' % (
        sum(1 for g in groups.values() if g), len(doc['apps']), (' · 지움 ' + ', '.join(gone)) if gone else ''))


if __name__ == '__main__':
    main()
