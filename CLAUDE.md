# 인스타그램 피드 자동 게시 (callme_santaman)

이 저장소는 인스타그램 게시용 사진을 **잠깐** 공개 주소에 올려두는 용도입니다.
사용자가 사진을 보내며 인스타에 올려달라고 하면 아래 순서를 따릅니다.

## 순서
0. **피드 먼저 보기**: 최근 게시물(이미지·캡션)을 API로 확인하고, 직전 2~3개의 디자인과 겹치지 않게 정한다.
1. **보정·꾸미기**: 아래 '피드 디자인 원칙'을 따른다. 1080px(1:1 또는 4:5). 한글 폰트가 없으면
   `apt-get install -y fonts-nanum fonts-nanum-extra`. 작업 파일은 저장소 밖(스크래치패드)에 둔다. 결과는 JPEG.
2. **글 작성**: 아래 '글 말투'를 따른다.
3. **게시 전 확인 (필수)**: 최종 이미지, 피드 3×3 미리보기(`python3 -I scripts/feed_preview.py <이미지> <출력>`),
   캡션 전문을 보여주고 승인을 받는다.
   사용자가 명확히 승인("올려줘", "승인" 등)하기 전에는 절대 게시하지 않는다. 수정 요청이 오면 고쳐서 다시 확인받는다.
4. **게시**: 승인 후 `scripts/insta_post.sh <캡션파일> <이미지1> [이미지2 ...]` 실행 (2장 이상이면 캐러셀).
   - 임시 브랜치에 사진을 올려 게시하고, 끝나면(실패해도) 임시 브랜치를 **바로 삭제**한다.
5. **보고**: 게시물 링크(permalink)와 GitHub 사진 삭제 여부를 알려준다.

## 규칙
- main 브랜치에는 사진을 커밋하지 않는다.
- 토큰은 환경의 Network secret(graph.facebook.com)으로 프록시가 자동으로 붙인다. 사용자에게 토큰을 채팅으로 요청하지 않는다.
- 인스타 사용자 ID: 17841457133848153, 하루 게시 한도 100개.
- 짧은 시간에 여러 개를 몰아서 올리지 않는다.

## 피드 디자인 원칙 (사용자 피드백 반영)
- 목표는 한 장이 아니라 **여러 장이 모인 피드 전체가 예쁜 것**. 원래 피드는 자연스러운 일상 사진(음식, 여행, 캠핑) 위주.
- **같은 글씨체·같은 배치를 반복하지 않는다.** 매번 바꾼다:
  - 글씨: 손글씨(NanumPen, NanumBrush, NanumBarunpen) / 고딕(NanumSquareRound, NanumBarunGothic) / 명조 등 돌려 쓰기
  - 배치: 구석 작은 메모, 아래쪽 한 줄, 세로 쓰기, 스티커·라벨처럼, 사진 속 공간(테이블·하늘) 위 등
  - **글자 없는 사진도 자주** 섞는다. 문구는 짧게, 사진이 주인공.
- 제목을 크게 넣은 디자인(초기 캠핑·트레일러 게시물)도 나쁘지 않다. 다만 **연달아 쓰지 말고 가끔** 섞는다.
  자연스러운 사진 / 가벼운 손글씨 메모 / 제대로 꾸민 디자인이 피드에 고르게 섞이도록 균형을 맞춘다.
- **여백**을 살린다. 글자와 장식은 사진의 빈 공간에 두고, 꽉 채우지 않는다. 피드 미리보기에서 한쪽으로
  쏠리거나(어두운 사진만 몰림, 글자 있는 칸만 몰림 등) 답답해 보이지 않는지 확인한다.
- 보정은 사진 본래 느낌을 살리는 정도로 가볍게. 원본 워터마크는 지우지 않는다.
- 프로필 그리드는 3:4로 잘려 보이므로, 중요한 대상이 가운데에 오게 한다.

## 글 말투
- 사용자 원래 말투: 짧고 편하고 장난스러움("존맛탱구리", "크아~", "~ㅎㅎ", "!!"). 시적인 문장·광고 문구는 피한다.
- 해시태그는 4~8개 정도, 내용에 맞게.
- 남의 사진이면 출처를 적고, 저작권 위험을 게시 전에 알려준다.

## 인플루언서들이 쓰는 방식 (참고해서 적용)
- **색감은 통일, 내용은 다양하게**: 모든 사진에 같은 기본 보정을 가볍게 깐다
  (기본값: 살짝 따뜻하게, 그림자 약간 들어올리기, 채도 +5% 안팎, 과한 필터 금지). 그 위에서 사진 종류와 꾸밈만 바꾼다.
- **번갈아 배치하는 패턴**: 대략 '자연스러운 사진 2장 : 글자·디자인 1장' 비율로 돌린다.
  예) 사진 → 사진 → 메모/디자인 → 사진 … 같은 종류가 3장 연속되지 않게.
- **비율**: 기본은 세로 4:5(1080×1350). 프로필 그리드는 3:4로 잘리므로 중요한 대상·글자는 가운데 안쪽에.
- **꾸밈 도구를 돌려 쓰기**: 손글씨 메모, 작은 라벨·스티커, 폴라로이드/필름 프레임, 큰 제목 디자인, 꾸밈 없음.
- **여러 장이면 캐러셀**로 묶어서 피드 칸 하나만 쓰기.

## 자전거 계정 (oneshot_bike, 옛 아이디 balkan_nando) — "오늘 자전거 사진 올려줘"
- **insta-bike 환경에서만** 작업한다. 이 환경의 graph.facebook.com 토큰은 balkan_nando 전용(산타맨 접근 불가).
  게시: `IG_USER=17841461959973519 scripts/insta_post.sh <캡션파일> <이미지>` (인자 순서: 캡션 먼저).
  Default 환경(산타맨 토큰)에서는 자전거 게시를 하지 않는다.
- 피드 확인·미리보기도 이 계정 기준: `GET /17841461959973519/media?fields=media_url,caption,timestamp`.
- **사진은 저작권 문제없는 무료 이미지만**: 위키미디어 커먼즈(commons.wikimedia.org API)에서
  CC0 / Public domain / CC BY / CC BY-SA만 쓴다. NC·ND, 라이선스 불명확, 로고·광고 위주 사진은 제외.
  사진 페이지에서 작가·라이선스를 확인하고, 캡션 맨 아래에 출처를 적는다:
  `📷 작가명 / Wikimedia Commons / 라이선스` (CC BY-SA면 보정본도 같은 라이선스라고 한 줄 덧붙인다).
- 커먼즈 접속: 위키미디어 로봇 정책상 User-Agent에 연락처가 있어야 한다(연락처는 예약 작업 설정에만 보관, 저장소에 적지 않음 — 없으면 사용자에게 묻는다).
  원본은 다운로드 제한이 심하니 `upload.wikimedia.org/wikipedia/commons/thumb/<a>/<ab>/<파일>/1920px-<파일>` 썸네일을 쓴다(thumb.wikimedia.org는 막혀 있음).
- 올린 사진 기록: 2026-12-09 "Mads Pedersen in Tourmalet.jpg"(레이스 포스터 스타일); 2026-12-09 브롬톤 캐러셀 "Brompton ventoux.JPG", "Brompton bicycle folded.jpg", "Brompton tgv avignon.JPG"(여행 일기장 스타일: 크림 종이·테이프·NanumPen·도장); 2026-12-10 "1975 Colnago Super (restored).jpg"(정비소 태그 + 스펙 시트 스타일: JetBrains Mono·NanumBarunpen); 2026-12-11 "Aldo Moser, Giro d'Italia 1965.jpg"(옛날 신문 1면 스타일: 흑백·세피아, NanumMyeongjo, 분홍 포인트); 2026-12-12 "Sa Calobra, Mallorca, España - Flickr - pom'..jpg"(운동 앱 코스 기록 카드 스타일: InterDisplay·NanumSquareEB·반투명 스탯 카드·NanumPen 메모); 2026-12-14 "Paris-Roubaix 2021 KM39 Gianni Moscon.jpg"(35mm 필름 프레임 스타일: 필름 구멍·주황 각인(DejaVu Sans Mono)·NanumBrush); 2026-12-15 캄파뇰로 변속기 4장 캐러셀 "Campagnolo bowden cable.jpg", "Schaltwerk C.jpg", "Deragliatore frontale lineare.jpg", "Campagnolo Record EPS Rear Derailleur.jpg"(박물관 전시 스타일: 표지 작은 라벨 + 미술관 벽 액자, Inter·NanumBarunGothic); 2026-12-16 파우스토 코피 4장 캐러셀 "Fausto Coppi, Tour de France 1952 01.jpg", "Fausto Coppi eet een sinaasappel - Fausto Coppi eating an orange.jpg", "Finish Parijs. Winnaar Fausto Coppi met bloemen, Bestanddeelnr 905-2273.jpg", "Fausto Coppi Stelvio.jpg"(빈티지 스포츠 잡지 표지 스타일: 흑백 + 노란 포인트, InterDisplay Black·NanumSquare_ac); 2026-12-17 알프 듀에즈 5장 캐러셀 "Alpe d'Huez, France (7957045090).jpg", "Alpe d'Huez, France (7957021508).jpg", "Alpe d'Huez - Bend 16.jpg", "Spectators Tour de France 2008.jpg", "Street painting at Tour de France 2008.jpg"(빈티지 항공우편 엽서 스타일: 크림 종이·빨강/파랑 사선 테두리·우표·소인, Liberation Serif Italic·NanumSquareRound); 2026-12-18 1960 비앙키 스페셜리시마 5장 캐러셀 "1960 Bianchi Specialissima "Campione d'Italia" Bicycle" 01, 07, 33, 20, 44(이탈리아 스티커 스타일: 흰 다이컷 스티커·첼레스테 원형 배지·삼색 줄, NanumGothic ExtraBold·FreeSans); 2026-12-20 지로 디탈리아 말리아 로사 5장 캐러셀 "Isaac del Toro maglia rosa.jpg", "GIRO4868 gruppo maglia rosa.jpg", "GIRO4875 gruppo maglia rosa.jpg", "Jerseys, Giro d'Italia 2023 (53309564695).jpg", "Trofeo Senza Fine, Giro d'Italia 2023 (53309339173).jpg"(레이스 배번 스타일: 안전핀 천 배번·분홍 라벨, DejaVu Sans Bold·NanumSquareB); 2026-12-21 플랑드르 돌길 언덕 4장 캐러셀 "Koppenberg hill 2.jpg", "Koppenberg cobbles.jpg", "2021 LottoBelgiumTour Muur 01.jpg", "Geraardsbergen - Muur 1.jpg"(미니멀 세로쓰기 스타일: 크림 여백·벨기에 국기 막대·세로 글씨, NanumMyeongjo ExtraBold·Inter); 2026-12-22 2018 인스브루크 여자 개인 TT 4장 캐러셀 "20180925 UCI Road World Championships Innsbruck Women Elite ITT" Anna van der Breggen 850 9105, Elisa Longo Borghini 850 8800, Marlen Reusser 850 9195, annemiek van Vleuten 850 9385(스톱워치 기록판 스타일: 반투명 검은 패널·라임색 7세그먼트 숫자, InterDisplay Black Italic·NanumSquareRound EB); 2026-12-23 에디 메르크스 자전거 4장 캐러셀 "Faema steel racing bike used by Eddy Merckx (26068021782).jpg", "1989 7-Eleven TEAM - Eddy Merckx 1-10.JPG", "Wiemu12.jpg", "Wiemu24.jpg"(파란 설계도 블루프린트 스타일: 모눈·치수선·표제란, Courier 10 Pitch·NanumGothicCoding); 2026-12-24 갈리비에 고개 크리스마스 5장 캐러셀 "Col du Galibier, France" (7956779848), (7956881272), (7956904430), (7956955794), "Panneaux cyclistes et C14 Col du Galibier ouvert au Lautaret.jpg"(눈 내리는 크리스마스 카드 스타일: 눈송이·빨간 라벨·김 서린 유리 카드, Bitstream Charter Bold Italic·NanumBarunGothic); 2026-12-25 스트라데 비안케 2022 5장 캐러셀 "Strade Bianche-30 (51963366107)", "-24 (51964654559)", "-25 (51964654379)", "-34 (51964928090)", "-41 (51964370971)"(레이스 입장권 티켓 스타일: 크림 종이·절취선·테라코타 테두리, Caladea Bold Italic·Carlito·NanumGothic Bold); 2026-12-28 브룩스 가죽 안장 5장 캐러셀 "A Brooks Genuine Leather Saddle.jpg", "Brooks B17-Titanium.jpg", "Brooks Professional.jpg", "Brooks saddle underside.jpg", "Heinz Stücke - verschlissene Brooks-Sättel (Glauchau 2015).jpg"(가죽 태그 스타일: 가죽 질감·크림 바느질·황동 구멍·눌러 찍은 글씨, DejaVu Serif Bold·NanumBarunpen Bold); 2026-12-29 몽 방투 5장 캐러셀 "Sommet du Mont Ventoux au soleil couchant.jpg", "160922-Ventoux-07.jpg", "Tour de France 2025 Mont Ventoux.jpg", "Mini borne routière, Cinglés du Mont Ventoux.jpg", "Sommet du Ventoux.jpg"(등고선 지도 스타일: 흰 등고선·▲ 표시·자간 넓은 라벨, Loma Bold·NanumGothic Bold); 2026-12-30 마리안 보스 5장 캐러셀 "Jumbo tour de france reims 1408748.jpg", "2022-07-31 - TDF Femmes - Lure - 302 (cropped).jpg", "2019 Fleche Wallonne 133.jpg", "2024 AGR start Visma bike Vos 4.jpg", "Cauberg Hill of Fame World Cycling Champion 2012 Marianne Vos.jpg"(선수 카드 스타일: 크림 카드·무지개 줄·이름판·번호 원, Liberation Sans Bold Italic·NanumSquare R); 2027-01-01 1976 데 로자 5장 캐러셀 "1976 De Rosa bicycle" 21, 36, 31, 44, 48(빈티지 카탈로그 스타일: 크림 종이·이중선 머리줄·pag. 번호·빨간 하트, FreeSerif Bold Italic·NanumMyeongjo Bold); 2027-01-02 밀라노–산레모 5장 캐러셀 "2019 Milan-Sanremo.jpg", "Breakaway, Milan-Sanremo 2016, Savona.jpg", "Finishing line 2017 Milan-Sanremo.jpg", "Mathieu van der Poel Milan-Sanremo 2023.jpg", "Arrivée de l'Italien Cavallotti à San Remo, en mars 1938 (Milan-San Remo).jpg"(리비에라 해변 차양 스타일: 파랑·크림 줄무늬 차양·노란 해님 번호, InterDisplay ExtraLight·NanumBarunGothic Light).
- **게시물 1개 = 사진 3~5장 캐러셀 (2026-12-15 사용자 요청)**: 한 주제(같은 선수·장소·자전거·부품 등)로 3~5장을 모아 캐러셀로 올린다.
  첫 장은 표지(가장 멋진 사진 + 꾸밈), 나머지는 같은 스타일로 가볍게 통일. 모두 1080×1350. 캡션에 장마다 출처를 적는다.
- 여러 장은 캐러셀: `IG_USER=17841461959973519 scripts/insta_post.sh <캡션파일> <이미지1> <이미지2> ...`(2~10장, 같은 비율).
- 주제: 로드 자전거 — 레이스·프로 선수, 산 고개·해안도로 라이딩, 클래식 프레임·부품 디테일 등을 번갈아.
  이미 올린 사진(최근 캡션의 출처)과 겹치지 않게 한다. 해상도 1080px 이상 원본만.
- **꾸미기 (사용자 요청)**: 가벼운 보정 + 이모티콘 + 멋진 글씨로 꾸민다. 꾸밈 주제는 매번 바꾼다
  (예: 레이스 포스터, 잡지 표지, 코스 기록 카드(거리·고도), 빈티지 엽서, 스펙 라벨, 필름 프레임, 손글씨 메모, 글자 없음).
  사진이 그대로 멋지면 거의 손대지 않고, 밋밋하면 일러스트·포스터 느낌으로 과감히 꾸며도 된다.
  직전 게시물과 같은 꾸밈·글씨체는 피한다. 사진 주인공(자전거·선수)은 가리지 않는다.
- **캡션 = 정보형**: 장난스러운 첫 줄 한 줄 + 사진 속 자전거/장소/대회/선수/부품에 대한 자세하고 정확한 정보
  (모델·연도·특징·역사·코스 정보 등, 커먼즈 설명과 확인된 사실만. 모르면 지어내지 않는다) + 이모티콘 적당히.
  맨 아래 출처(정확하게: 작가, 원본 제목/파일명, 라이선스, "Wikimedia Commons")와 해시태그 6~10개.
  **캡션에 URL을 넣지 않는다**: 2026-12-09 링크가 여러 개 든 캡션 뒤 '사이버 보안(악성 링크 의심)'으로 계정이 하루 제한됐다.
  출처는 작가·파일명·라이선스·커먼즈 이름만 글로 적는다. 당분간 하루 1개만 게시하고 프로필·아이디 변경은 자제한다.
  해시태그 예: #로드바이크 #자전거스타그램 #라이딩 #로드자전거 #cycling #roadbike + 내용 맞춤 태그.
- 게시 전 승인 절차는 위 규칙과 같다(승인 전 게시 금지).
- **매일 1장 (예약 작업, 한국시간 오전 10시 준비)**: 사진 고르기~꾸미기~캡션까지 준비하고,
  최종 이미지·피드 미리보기·캡션을 보여준 뒤 승인을 기다린다. 승인("올려줘")하면 그때 게시한다.
- **사용자가 사진을 보내며 올려달라고 하면**: 그 사진으로 같은 방식(보정·꾸미기·정보형 캡션·태그)으로 만들어
  확인받고, 승인되는 즉시 게시한다. 사용자 사진이면 출처 표기는 생략(남의 사진이면 출처·저작권 위험 확인).
  그날 이미 예약 게시물이 올라갔어도 추가로 올릴 수 있다(하루 한도 100개, 몰아서 여러 장은 피함).

## 스포츠 계정 (wipp.sports): "오늘 스포츠 소식 만들어줘"
- `.claude/skills/wipp-sports-feed/SKILL.md`를 따른다. insta-bike 환경에서 작업한다(뉴스·커먼즈 접속 허용됨).
- 이 계정은 토큰이 없어 `scripts/insta_post.sh`로 게시하지 않는다. 카드·캡션을 폰 페이지로 만들어 주면 사용자가 인스타 앱에서 직접 올린다.

## 노래 계정 (song.on.air) — "오늘의 노래는 ○○", "이 노래 올려줘"
- **`docs/song_on_air.md`를 먼저 읽고 그대로 따른다.** 카드·캡션·휴대폰용 페이지는 `scripts/song/make_song.py`로 만든다.
- 이 계정은 위의 사진 피드 디자인·자전거 규칙을 따르지 않는다. 게시 전 승인 규칙은 같다.
- song.on.air 토큰이 없는 환경에서는 API로 게시하지 않고, 휴대폰용 페이지를 비공개 아티팩트로 줘서 사용자가 인스타 앱에서 올리게 한다.
