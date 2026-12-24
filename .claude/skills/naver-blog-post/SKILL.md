---
name: naver-blog-post
description: 블로그 올리기 스킬. 사진·노래·영상·동화·이야기를 받아 표지, 가사 카드, 영상, 블로그 글(제목·본문·태그)을 만들고 복붙용 "한번에 복사" 창까지 띄운다. "블로그 올리기", "블로그에 올릴 스타일로 만들어줘", "블로그 글 만들어줘", "복붙하게 띄워줘", "html로 띄워줘", 네이버 블로그·포스트, 자작곡 가사 영상, 자전거(oneshot_bike) 블로그 이미지 요청에 사용.
---

# 블로그 올리기

사용자가 "블로그에 올릴 스타일로 만들어줘"라고 하면 **아래 1~6을 끝까지** 해서 복사 창을 띄우라는 뜻이다.
중간 결과만 주고 멈추지 않는다. 블로그에 직접 게시하지는 않는다(사용자가 붙여넣는다).

사용자 컴퓨터에서 실행 중이고 `~/.claude/skills/naver-blog-post`에 원래 스킬이 있으면 그 `SKILL.md`, `assets/styles`,
`scripts`(render_long.py, make_copy_page.py, make_insta.py)를 먼저 읽고 함께 쓴다. 서로 다르면 원래 스킬의 글 스타일을 따른다.

## 순서
1. **재료 확인**: 사진을 모두 직접 본다. 노래 영상이면 화면에서 가사와 가사가 바뀌는 시간을 읽는다.
2. **표지와 카드**: `make_media.py media.json images` → 미리보기 `sheet_*.jpg`를 눈으로 확인.
3. **영상** (노래가 있을 때): `make_media.py media.json video wide`(블로그 16:9).
   인스타용도 필요하면 `video feed`(4:5, 일반 게시물). 첫 3초는 제목 표지이고, 표지 JPG도 따로 준다.
4. **글**: 꾸민 제목, 본문, 태그 10개 안팎.
5. **복사 창**: `make_post.py post.json 출력폴더` → `node check_html.js /절대경로/블로그_한번에복사.html 미리보기.png`로 버튼 확인.
6. **띄우기** (꼭 한다):
   - 클라우드 세션: HTML을 **비공개 아티팩트**로 만들어 링크를 준다. 채팅 미리보기에서는 버튼이 안 눌리므로 HTML 파일만 보내고 끝내지 않는다.
   - 사용자 컴퓨터 세션: 웨일이나 크롬으로 HTML을 바로 연다. 창이 떴는지 확인하지 못했으면 그렇게 말한다.
   - 영상과 표지는 파일 카드로 보낸다. 파일 이름은 영문. 글 속의 파일 이름은 눌러도 열리지 않는다.

붙이는 순서 안내: 제목 복사 → 「동영상」 버튼으로 영상 올리기 → 본문 복사 → 태그 복사(태그 칸 말고 **본문 맨 아래**).
본문은 긴 이미지 한 장이라 검색에 안 잡힌다. 검색이 필요하면 "글자만 복사"로 글을 이미지 아래에 붙이라고 알려준다.

## 지킬 것
- **아이 얼굴은 나오지 않게** 한다. `bounds`로 얼굴을 잘라내고 결과를 눈으로 확인한다. 지나가는 사람도 잘라낸다.
- 말투는 짧고 편하고 장난스럽게("ㅎㅎ", "ㅋㅋ", "!!"). 시적인 문장, 광고 문구는 피한다.
- 제목 글씨에 빨간색을 쓰지 않는다(진한 갈색 + 파랑).
- 사진만 보고 지어낸 설명(장소, 상황)은 사용자에게 확인해 달라고 짚어준다.
- 가사는 고치지 않고 그대로 쓴다. AI 앱으로 만든 곡이면 그렇게 적는다.
- 남의 사진이면 출처를 적고 저작권 위험을 미리 알린다.
- 영상은 H.264 yuv420p로 만든다(yuv444p는 윈도우에서 재생 오류). `ffprobe`로 확인한다.
- 사진, 영상, 가족 정보는 저장소에 커밋하지 않는다. 작업 파일은 스크래치패드에 둔다.

## 준비 (클라우드)
```bash
apt-get update && apt-get install -y fonts-nanum fonts-nanum-extra
```
ffmpeg, node playwright, Pillow도 필요하다.

## media.json
`crop`=[중심x, 중심y, 너비], `bounds`=[x0,y0,x1,y1] 모두 0~1 비율. bounds 밖은 절대 안 나온다.
색 `theme`: berry green gray yellow sky / 스티커: berry daisy ball leaf flower paw. 시간은 노래 시작 기준 초.
```json
{"name":"song","out":"/작업폴더","title":["첫 줄(파랑)","둘째 줄","셋째 줄"],"credit":"작사 이름",
 "cover":{"photo":"/a.jpg","crop":[0.5,0.4,0.6],"stickers":["berry","daisy"]},
 "cards":[{"name":"card1","photo":"/a.jpg","crop":[0.5,0.5,1],"bounds":[0,0.3,1,1],"theme":"green","text_pos":"top","text":"가사\n둘째 줄"}],
 "video":{"audio":"/song.mp4","end":157,
  "scenes":[{"start":0,"photo":"/a.jpg","crop":[0.5,0.5,1],"theme":"berry","stickers":["berry","paw"]},
            {"start":20,"theme":"sky","collage":[{"photo":"/a.jpg"},{"photo":"/b.jpg"},{"photo":"/c.jpg"},{"photo":"/d.jpg"}]}],
  "lines":[[5.2,"가사 한 줄"],[9.0,"다음 줄"]]}}
```

## post.json
```json
{"dir":"/사진폴더","title":"🐶 꾸민 제목 ⋆｡˚","video":"song.mp4","tags":"#태그1 #태그2","sign":"작사 : 이름",
 "theme":{"bg":"#fff4ec","ink":"#4a2a26","point":"#2c5ca6"},
 "body":[["img","cover.jpg"],["p","소개 글"],["h","🐾 소제목"],["img","card1.jpg"],["p","이야기"]]}
```
영상이 없으면 `video`를 뺀다. 본문이 16000px을 넘으면 줄인다.

## 자전거 블로그 (oneshot_bike)
- 스타일은 저장소의 `docs/oneshot_bike_style.md`, 규칙은 `CLAUDE.md`의 자전거 계정 부분을 따른다.
- 긴 본문 이미지: `BLOG_SRC=<작업폴더> python3 bike/posts.py <출력폴더> [글번호]` (`posts2.py`도 같은 방식). Inter와 나눔 폰트 필요.
- 글마다 제목, 본문 이미지, 사진 출처, 태그를 복사하게 하고, 기존 아티팩트 "oneshot_bike 블로그 게시 준비"가 있으면 거기에 새 글을 더한다.

## 다른 스킬
동화책 낭독 영상은 `storybook-video` 스킬로 만든 뒤 여기 4번부터 이어서 한다.
