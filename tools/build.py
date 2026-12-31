#!/usr/bin/env python3
"""오호라 놀이터 정적 페이지 만들기.

registry.json을 읽어서 아래 파일을 새로 만듭니다.
  info/<id>.html   작품마다 소개·하는 법 페이지
  sitemap.xml      구글 검색 등록용 목록
새 작품을 추가한 뒤에는:  python3 tools/build.py
"""
import json, html, os, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
reg = json.load(open(os.path.join(ROOT, 'registry.json'), encoding='utf-8'))
site = reg['site']
rooms = {r['id']: r for r in reg['rooms']}
e = html.escape

HEAD = '''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<link rel="canonical" href="{canon}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}assets/site.css">
<!-- Google Analytics (방문 통계) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-TXVCBYMSYG"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-TXVCBYMSYG');</script>
</head>
<body>
<header class="topnav">
  <a class="home" href="{up}">오호라 <span>놀이터</span></a>
  <nav><a href="{up}#games">🎮 게임방</a><a href="{up}#practice">🛠 연습장</a><a href="{up}about.html">놀이터 소개</a></nav>
</header>
'''

FOOT = '''<footer class="site">
  만든 사람 · {owner}와 글로 · 문의 <a href="mailto:{email}">{email}</a><br>
  <a href="{up}about.html">놀이터 소개</a> · <a href="{up}privacy.html">개인정보처리방침</a> ·
  공부는 <a href="https://ohora.ai.kr" target="_blank" rel="noopener">오호라 학습 사이트</a>에서 해요
</footer>
</body>
</html>
'''


def find_desc(it):
    """검색에 보이는 소개말. find는 사람들이 검색하는 말 (예: 무료 미로 게임)"""
    d = it['desc']
    if not it.get('find'): return d
    return d + ('' if d[-1] in '.!?' else '.') + f" 설치 없이 바로 하는 {it['find']}."


def info_page(it):
    room = rooms[it['room']]
    up = '../'
    others = [o for o in reg['items'] if o['id'] != it['id']]
    out = HEAD.format(title=e(f"{it['title']} · {it['find']} | {site['name']}") if it.get('find') else e(f"{it['title']} · 하는 법과 소개 | {site['name']}"),
                      desc=e(find_desc(it)), canon=f"{site['url']}/info/{it['id']}.html", up=up)
    out += f'''<main class="page">
  <section class="hero" style="background:linear-gradient(135deg,{it['color']}22,{it['color']}55)">
    <div class="emo" aria-hidden="true">{e(it['emoji'])}</div>
    <div class="txt">
      <div class="jua" style="color:#5a6b55">{e(room['icon'])} {e(room['name'])}</div>
      <h1>{e(it['title'])}</h1>
      <div class="badges"><span class="age">{e(it['age'])}</span>{''.join(f'<span>{e(t)}</span>' for t in it['tags'])}</div>
      <a class="play" href="{up}play.html?g={it['id']}">▶ 바로 하기</a>
    </div>
  </section>

  <h2>어떤 {({'games':'게임','practice':'연습장'}).get(it['room'],'놀이')}인가요</h2>
  <p class="lead">{e(it['intro'])}</p>

  <h2>하는 법</h2>
  <div class="box"><ol>{''.join(f'<li>{e(x)}</li>' for x in it['howto'])}</ol></div>

  <h2>잘하는 요령</h2>
  <div class="box"><ul>{''.join(f'<li>{e(x)}</li>' for x in it['tips'])}</ul></div>

  <h2>만든 이야기</h2>
  <p class="story">{e(it['story'])}</p>

  <p style="text-align:center;margin-top:28px"><a class="play" href="{up}play.html?g={it['id']}">▶ {e(it['title'])} 하러 가기</a></p>

  <h2>다른 작품도 해 보세요</h2>
  <div class="more">{''.join(f'<a href="{o["id"]}.html"><span class="e">{e(o["emoji"])}</span><b>{e(o["title"])}</b></a>' for o in others)}</div>
</main>
'''
    out += FOOT.format(owner=e(site['owner']), email=e(site['email']), up=up)
    return out


os.makedirs(os.path.join(ROOT, 'info'), exist_ok=True)
for it in reg['items']:
    with open(os.path.join(ROOT, 'info', it['id'] + '.html'), 'w', encoding='utf-8') as f:
        f.write(info_page(it))

today = datetime.date.today().isoformat()
urls = ['', 'about.html', 'privacy.html'] + [f"info/{it['id']}.html" for it in reg['items']]
sm = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in urls:
    sm.append(f'  <url><loc>{site["url"]}/{u}</loc><lastmod>{today}</lastmod></url>')
sm.append('</urlset>')
open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write('\n'.join(sm) + '\n')
print(f"info 페이지 {len(reg['items'])}개, sitemap.xml 주소 {len(urls)}개를 만들었어요.")
