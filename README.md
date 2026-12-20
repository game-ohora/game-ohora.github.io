# 오호라 놀이터

코딩하는그랜파(이구남)와 글로가 함께 만든 웹 게임·연습장 모음입니다.

- 주소: https://game.ohora.ai.kr (예전 주소 game-ohora.github.io도 자동으로 넘어옴)
- 첫 화면: `index.html` (목록은 `registry.json`에서 읽어 옵니다)
- 게임방: `games/` 폴더
- 연습장: `practice/` 폴더

- 게임 실행 화면: `play.html?g=<id>` (위쪽에 놀이터·하는 법·크게 보기 막대)
- 작품 소개 페이지: `info/<id>.html` (tools/build.py가 만듦)
- 놀이터 소개 `about.html`, 개인정보처리방침 `privacy.html`, `sitemap.xml`, `robots.txt`

## 새 작품 추가하는 법
1. HTML 파일 하나를 `games/` 또는 `practice/` 폴더에 넣습니다.
2. `registry.json`의 `items`에 항목 하나를 추가합니다.
   (`room`, `file`, `emoji`, `title`, `desc`, `age`, `tags`, `color`, `added`, `intro`, `howto`, `tips`, `story`)
3. `python3 tools/build.py`를 실행해 소개 페이지와 sitemap.xml을 새로 만듭니다.

첫 화면 코드는 고칠 필요가 없습니다.
