# oneshot_bike 작업 스타일 가이드

자전거 인스타 계정 **oneshot_bike**(옛 아이디 balkan_nando, 프로필 이름 "나만의 바이크 정보")에
매일 로드 자전거 사진을 올리는 방식 정리. 새 세션은 이 파일과 `CLAUDE.md`의 '자전거 계정' 절을 먼저 읽는다.

---

## 1. 기본 원칙 (절대 지킬 것)

| 항목 | 규칙 |
|---|---|
| 승인 | 사용자가 **"올려줘"** 등으로 명확히 승인하기 전에는 절대 게시하지 않는다. 수정 요청 → 고쳐서 다시 확인. |
| 보여주기 | 준비되면 **최종 이미지 + 피드 3×3 미리보기를 이 창에 파일로 띄우고**(SendUserFile) 캡션 전문을 보여준 뒤 대기. 사진 없이 글만 보여주지 않는다. |
| 3~5장 캐러셀 | 게시물 1개는 **한 주제로 사진 3~5장**을 묶은 캐러셀. 첫 장은 표지(꾸밈), 나머지는 같은 스타일로 가볍게. 캡션에 장마다 출처(1/5, 2/5 …). |
| 하루 1개 | 당분간 하루 1개만. 그날 이미 올렸으면 승인 후에도 몇 시간 간격을 둘지 묻는다. |
| URL 금지 | **캡션에 URL을 절대 넣지 않는다.** (2026-12-09 링크 여러 개 든 캡션 뒤 '사이버 보안' 사유로 계정이 하루 제한됨) |
| 저작권 | 위키미디어 커먼즈의 **CC0 / Public domain / CC BY / CC BY-SA**만. NC·ND·불명확 라이선스·로고/광고 위주 사진 제외. |
| 사실 | 캡션 정보는 커먼즈 설명·확인된 사실만. 모르면 쓰지 않거나 "약", "자료마다 다름"으로 표시하고 사용자에게 알린다. |
| 비밀 | 토큰은 채팅으로 받지 않는다(환경 Network secret). 커먼즈 User-Agent 연락처는 **예약 작업 설정에만** 두고 저장소·캡션에 적지 않는다. 없으면 사용자에게 묻는다. |
| 프로필 | 프로필·아이디 변경은 당분간 자제. |
| 저장소 | main에 사진 커밋 금지. 작업 파일은 스크래치패드에. |

## 2. 환경

- **insta-bike 환경에서만** 작업. 이 환경의 graph.facebook.com 토큰은 balkan_nando(oneshot_bike) 전용.
  Default 환경(산타맨 토큰)에서는 자전거 게시를 하지 않는다.
- 계정 ID: `17841461959973519` (산타맨은 17841457133848153 — 섞지 말 것)
- 예약 작업: 한국시간 오전 9:50 실행(10시 준비 완료 목표), 이 세션으로 들어오도록 설정됨.

## 3. 하루 작업 순서

1. **피드 확인**
   `curl -s "https://graph.facebook.com/v21.0/17841461959973519/media?fields=caption,timestamp,permalink&limit=5"`
   + `CLAUDE.md`의 '올린 사진 기록'을 보고 사진·주제·꾸밈·글씨체가 겹치지 않게 정한다.
   어제 준비했는데 승인 안 된 게시물이 있으면 새로 만들지 말고 그것을 다시 띄워도 된다.
2. **사진 찾기** (커먼즈, 4절)
   주제를 돌려 쓴다: 레이스·프로 선수 / 산 고개·해안도로 / 클래식 프레임 / 부품 디테일 / 역사 사진.
   해상도 1080px 이상. 후보 2~3장을 받아 나란히 붙인 시트로 비교해서 고른다.
3. **보정·꾸미기** (5절) → 1080×1350 JPEG.
4. **캡션 작성** (6절) → 텍스트 파일.
5. **미리보기**
   `IG_USER=17841461959973519 python3 -I scripts/feed_preview.py <이미지> <미리보기.jpg>`
6. **이 창에 보여주고 승인 대기**: 이미지·미리보기 SendUserFile + 캡션 전문 코드블록 + 확인할 점(검증 못 한 사실 등).
   마지막에 "이 ○○ 사진과 위 캡션으로 oneshot_bike에 올릴까요? ("올려줘")"로 끝낸다.
7. **게시** (승인 후)
   - 1장: `IG_USER=17841461959973519 scripts/insta_post.sh <캡션파일> <이미지>` (**캡션 먼저**)
   - 여러 장(2~10장, 같은 비율): `IG_USER=17841461959973519 scripts/insta_post.sh <캡션파일> <이미지1> <이미지2> ...`
   - 스크립트가 tmp-post 브랜치에 사진을 잠깐 올렸다가 게시 후 바로 지운다.
8. **보고**: 게시물 링크 + "GitHub 사진 삭제 완료" 여부.
9. **기록**: `CLAUDE.md`의 '올린 사진 기록'에 날짜·파일명·꾸밈 스타일(글씨체 포함) 추가 → 작업 브랜치에 커밋·푸시.

사용자가 직접 사진을 보내거나 특정 사진을 요청하면 같은 방식으로 만들어 확인받고 승인 즉시 게시한다
(사용자 본인 사진이면 출처 생략, 남의 사진이면 출처·저작권 위험을 먼저 알린다).

## 4. 위키미디어 커먼즈 사용법

- API: `https://commons.wikimedia.org/w/api.php` (generator=search / categorymembers + prop=imageinfo + extmetadata
  `LicenseShortName|Artist|ImageDescription|DateTimeOriginal`)
- **User-Agent에 연락처 필수** (로봇 정책): `InstaBikeFeed/1.0 (personal non-commercial use; contact: <연락처>)`
  연락처는 예약 작업 프롬프트에 있다. 가짜·일반 UA로 우회하지 않는다.
- 다운로드는 1920px 썸네일만:
  `https://upload.wikimedia.org/wikipedia/commons/thumb/<a>/<ab>/<파일명>/1920px-<파일명>`
  (`<ab>` = 공백을 `_`로 바꾼 파일명의 md5 앞 2글자, `<a>` = 그 첫 글자, 파일명은 URL 인코딩).
  `thumb.wikimedia.org`는 프록시에서 막혀 있다.
- **429(Too Many Requests)가 자주 난다**: 요청 사이 몇 초~30초씩 쉬고(파이썬 `time.sleep`, 셸 `sleep`은 막힘) 천천히 재시도.
  검색은 짧은 키워드(예: "Paris-Roubaix")가 결과가 좋다.
- 받은 파일은 새 빈 폴더에 두고, 다루는 파이썬은 `python3 -I`로 실행.

## 5. 디자인 스타일

### 공통 보정 (모든 사진에 가볍게)
```python
r,g,b = img.split()
r = r.point(lambda v: min(255, v*1.03+2))   # 살짝 따뜻하게
b = b.point(lambda v: v*0.97)
img = Image.merge("RGB",(r,g,b)).point(lambda v: int(v+max(0,40-v)*0.35))  # 그림자 들어올리기
img = ImageEnhance.Color(img).enhance(1.05)  # 채도 +5%
```
과한 필터 금지. 원본 워터마크는 지우지 않는다.

### 꾸밈 주제 — 매번 바꾼다 (직전 게시물과 같은 꾸밈·글씨체 금지)
지금까지 쓴 것:

| 날짜 | 사진 | 꾸밈 | 글씨 |
|---|---|---|---|
| 12-09 | Tourmalet, Mads Pedersen | 레이스 포스터 (큰 이탤릭 제목 + 고도 배지) | 굵은 영문 + NanumPen |
| 12-09 | 브롬톤 3장 캐러셀 | 여행 일기장 (크림 종이·마스킹테이프·도장) | NanumPen |
| 12-10 | 1975 Colnago Super | 정비소 태그 + 스펙 시트 | JetBrains Mono · NanumBarunpen |
| 12-11 | Stelvio 1965, Aldo Moser | 옛날 신문 1면 (흑백·세피아, 분홍 포인트) | NanumMyeongjo |
| 12-12 | Sa Calobra, 마요르카 | 운동 앱 코스 기록 카드 (반투명 스탯 카드) | InterDisplay · NanumSquareEB · NanumPen |
| 12-14 | Paris-Roubaix 2021, Moscon | 35mm 필름 프레임 (필름 구멍·주황 각인) | DejaVu Sans Mono · NanumBrush |

아직 안 쓴 아이디어: 잡지 표지, 빈티지 엽서(우표·소인), 폴라로이드, 손글씨 메모만, 스티커·라벨, 지도/고도 그래프,
일러스트·포스터 변환, **글자 없음**(사진이 그대로 멋질 때).

### 레이아웃 규칙
- 1080×1350(4:5). 프로필 그리드는 3:4로 잘리므로 **주인공(자전거·선수)과 글자는 가운데 안쪽**.
- 글자·장식은 하늘·잔디·벽 같은 **빈 공간**에. 주인공을 가리지 않는다(헬멧·얼굴 위에 글자 X).
- 바쁜 배경 위 글자는 그림자(블러 4px)나 반투명 판을 깔아 읽히게.
- 문구는 짧고 장난스럽게("북쪽의 지옥 / 진흙 풀코스 서비스", "라이더 발견!").
- 렌더 후 반드시 이미지를 직접 열어 겹침·가독성·잘림을 확인하고 고친다.

### 글꼴·이모지 팁
- 한글: `/usr/share/fonts/truetype/nanum/` (NanumPen, NanumBrush, NanumBarunpen, NanumMyeongjo, NanumSquare*, NanumSquareRound* 등).
  없으면 `apt-get install -y fonts-nanum fonts-nanum-extra`.
- 영문: Inter / InterDisplay(`/usr/share/fonts/opentype/inter/`), JetBrains Mono, DejaVu Sans Mono.
- **이모지는 글자 속에 넣으면 네모(두부)로 깨진다** → NotoColorEmoji를 크기 109, `embedded_color=True`로 따로 그려 줄여서 붙인다:
```python
emf = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
def emoji(ch, size):
    e = Image.new("RGBA",(140,140)); ImageDraw.Draw(e).text((0,0),ch,font=emf,embedded_color=True)
    return e.crop(e.getbbox()).resize((size,size), Image.LANCZOS)
```

## 6. 캡션 스타일 (정보형)

구성:
1. **장난스러운 첫 줄 한 줄** — 짧고 편하게, "ㅋㅋ", "!!", 이모지. (예: "세차 예약 시급합니다… 사람도 자전거도 🚿💦ㅋㅋ")
2. **제목 줄** — 국기 + 장소/대회/모델 (한글 + 원어)
3. **설명 문단** — 무엇인지, 역사, 특징
4. **📌 포인트 목록** — 코스 수치, 대회 이야기, 모델·부품·연도 등 3~4개
5. 필요하면 🚲/🔍 한 줄 (사진 속 자전거·찾아보기 포인트)
6. **출처** (URL 없이, 정확하게):
   ```
   📷 작가명 / Wikimedia Commons / 라이선스
   원본: "파일 제목" (촬영 연월, 알면)
   보정·꾸밈 이미지도 CC BY-SA x.x로 공유합니다.   ← CC BY-SA일 때만
   ```
7. **해시태그 6~10개**: `#로드바이크 #자전거스타그램 #라이딩 #로드자전거 #cycling #roadbike` + 내용 맞춤(장소·대회·브랜드).

말투: 친근한 존댓말 + 장난. 시적인 문장·광고 문구 X. 수치·사실이 불확실하면 "약", "자료마다 조금씩 달라요"를 붙이고,
보여줄 때 '확인할 점'으로 사용자에게 따로 알린다.

## 7. 피드 전체 균형

- 3×3 미리보기에서 같은 톤(어두운 사진·글자 많은 칸)이 몰리지 않게.
- 크게 꾸민 디자인이 연달아 나오면 다음은 글자 없는 사진이나 작은 메모로 숨 쉬게.
- 주제도 번갈아: 선수/레이스 → 장소/코스 → 클래식 자전거 → 역사 …
