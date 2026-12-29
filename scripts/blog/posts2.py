"""블로그 №08~№13 (2026-12-16 ~ 12-22 인스타 게시물)."""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import posts
from posts import TAGS0

CP = "dl9/"
AH = "dl10/"
BI = "dl11/1960_Bianchi_Specialissima_\"Campione_d'Italia\"_Bicycle_"
GI = "dl12/"
FL = "dl13/"
TT = "dl14/20180925_UCI_Road_World_Championships_Innsbruck_Women_Elite_ITT_"

POSTS = {
"08_coppi": dict(
  no="№08", title=["챔피언 중의", "챔피언, 코피"], sub="FAUSTO COPPI  ·  1919–1960  ·  IL CAMPIONISSIMO", date="2026.12.16",
  intro=["이탈리아가 낳은 자전거 전설 **파우스토 코피**", "별명은 '일 캄피오니시모' = 챔피언 중의 챔피언", "지로 5회 · 투르 2회 우승의 주인공이에요"],
  sections=[
    ("01", "오늘의 피드 컷", [["out/coppi1.jpg", "out/coppi2.jpg"]], ["빈티지 스포츠 잡지 표지 스타일", "흑백 사진 위에 **노란 포인트**"]),
    ("02", "1952 투르 드 프랑스", [[(CP + "Fausto_Coppi,_Tour_de_France_1952_01.jpg", None)]], ["저지에 큼직한 **BIANCHI** 글씨", "이탈리아 자전거 브랜드 비앙키 팀 소속", "1949년엔 처음으로 지로와 투르를 같은 해에 우승"]),
    ("03", "레이스 중 오렌지 한 입", [[(CP + "Fausto_Coppi_eet_een_sinaasappel_-_Fausto_Coppi_eating_an_orange.jpg", None)]], ["1952년 7월 18일, 달리면서 **오렌지** 냠", "어깨에 두른 건 펑크 대비 예비 타이어", "울 저지에 천 모자, 70년 전 투르 감성"]),
    ("04", "파리 결승, 그리고 스텔비오", [[(CP + "Finish_Parijs._Winnaar_Fausto_Coppi_met_bloemen,_Bestanddeelnr_905-2273.jpg", None), ("dl8/Fausto_Coppi_Stelvio.jpg", None)]], ["왼쪽: 꽃다발을 안은 1952년 투르 우승자", "오른쪽: 스텔비오 고개의 코피 기념비", "지로 최고 지점의 영예 **치마 코피**가 그의 이름에서"]),
  ],
  msg=["오렌지 먹으면서도", "**챔피언**은 챔피언"],
  sources=["J.D. Noske (Anefo)  —  \"Fausto Coppi, Tour de France 1952 01\"  (CC0)", "Nationaal Archief (Anefo)  —  \"Fausto Coppi eet een sinaasappel - Fausto Coppi eating an orange\"  (No restrictions)", "Daan Noske (Anefo)  —  \"Finish Parijs. Winnaar Fausto Coppi met bloemen, Bestanddeelnr 905-2273\"  (CC0)", "Andreas Stiasny  —  \"Fausto Coppi Stelvio\"  (CC BY-SA 3.0)", "CC BY-SA 사진의 보정·편집본은 같은 라이선스로 공유합니다."],
  tags="#파우스토코피 #faustocoppi #투르드프랑스 #지로디탈리아 #사이클링역사 #빈티지사이클링 #로드바이크 #자전거스타그램"),

"09_alpedhuez": dict(
  no="№09", title=["21번 꺾으면", "알프 듀에즈"], sub="ALPE D'HUEZ  ·  21 HAIRPINS  ·  TOUR DE FRANCE", date="2026.12.17",
  intro=["프랑스 알프스 이제르의 스키 마을", "투르 드 프랑스에서 가장 유명한 오르막", "**21개 헤어핀**을 타고 올라가요"],
  sections=[
    ("01", "오늘의 피드 컷", [["out/ahz1.jpg", "out/ahz2.jpg"]], ["빈티지 항공우편 엽서 스타일", "크림 종이 · 빨강/파랑 사선 테두리 · **우표와 소인**"]),
    ("02", "헤어핀 안쪽", [[(AH + "Alpe_d'Huez,_France_(7957045090).jpg", None)]], ["약 13.8km · 평균 약 8% · 꼭대기 해발 약 1,850m", "(수치는 자료마다 조금씩 달라요)", "바닥엔 선수 이름 **응원 낙서**"]),
    ("03", "위에서 본 꼬불길", [[(AH + "Alpe_d'Huez,_France_(7957021508).jpg", None)]], ["아래 마을 르 부르두아장에서 시작", "1952년 투르 첫 산악 결승, 첫 우승자는 **파우스토 코피**", "커브 번호는 21번부터 1번까지 거꾸로"]),
    ("04", "16번 커브와 응원 문화", [[(AH + "Alpe_d'Huez_-_Bend_16.jpg", None)], [(AH + "Spectators_Tour_de_France_2008.jpg", None), (AH + "Street_painting_at_Tour_de_France_2008.jpg", None)]], ["커브마다 이곳 스테이지 우승자 이름표 (16번: 1979 요프 주테멜크)", "투르가 오는 날엔 길가가 **관중으로 꽉**", "2008년 우승 카를로스 사스트레 → 종합 우승까지"]),
  ],
  msg=["21번 꺾고 나면", "**다리가 내 다리가 아님**"],
  sources=["Robbie Shade  —  \"Alpe d'Huez, France (7957045090)\", \"(7957021508)\"  (CC BY 2.0)", "McSmit  —  \"Alpe d'Huez - Bend 16\"  (CC BY-SA 3.0)", "Zehnfinger  —  \"Spectators Tour de France 2008\", \"Street painting at Tour de France 2008\"  (CC BY-SA 3.0)", "CC BY-SA 사진의 보정·편집본은 같은 라이선스로 공유합니다."],
  tags="#알프듀에즈 #alpedhuez #투르드프랑스 #tourdefrance #헤어핀 #업힐 #로드바이크 #자전거스타그램"),

"10_bianchi": dict(
  no="№10", title=["빨간 비앙키", "1960 스페셜리시마"], sub="BIANCHI SPECIALISSIMA  ·  CAMPIONE D'ITALIA  ·  1960", date="2026.12.18",
  intro=["1885년 밀라노에서 시작한 이탈리아 자전거 회사 **비앙키**", "상징색은 민트빛 '첼레스테'인데", "이 자전거는 **빨간 메탈릭**이에요"],
  sections=[
    ("01", "오늘의 피드 컷", [["out/bianchi1.jpg", "out/bianchi2.jpg"]], ["이탈리아 스티커 스타일", "흰 다이컷 스티커 · 첼레스테 배지 · **삼색 줄**"]),
    ("02", "풀 바이크", [[(BI + "01.jpg", None)]], ["크롬 도금 러그로 이어 붙인 **클래식 스틸** 프레임", "코피도 비앙키 팀 소속이었어요", "'캄피오네 디탈리아' = 이탈리아 챔피언"]),
    ("03", "헤드 배지와 로고", [[(BI + "07.jpg", None), (BI + "33.jpg", None)]], ["왼쪽: 독수리와 왕관이 들어간 옛 **헤드 배지**", "오른쪽: 탑튜브의 'Specialissima' 필기체 로고", "브레이크엔 'Universal Mod.61' 각인"]),
    ("04", "크랭크와 핸들", [[(BI + "20.jpg", None), (BI + "44.jpg", None)]], ["왼쪽: 더블 체인링 크랭크 + **토클립 페달**", "오른쪽: 은색 스템 + 이탈리아 삼색 바 테이프", "60년 넘어도 반짝반짝"]),
  ],
  msg=["비앙키 = 민트?", "**빨강**도 멋있잖아요"],
  sources=["ktk17028  —  \"1960 Bianchi Specialissima \"Campione d'Italia\" Bicycle\" 01, 07, 33, 20, 44  (CC BY 2.0)"],
  tags="#비앙키 #bianchi #빈티지자전거 #vintagebike #클래식자전거 #강철프레임 #로드바이크 #자전거스타그램"),

"11_giro": dict(
  no="№11", title=["분홍 옷 =", "1등 옷"], sub="GIRO D'ITALIA  ·  MAGLIA ROSA  ·  SINCE 1931", date="2026.12.20",
  intro=["1909년에 시작한 이탈리아 일주 **지로 디탈리아**", "종합 1위는 분홍 저지 '말리아 로사'", "신문 '라 가체타 델로 스포르트'의 **분홍 종이** 색이에요"],
  sections=[
    ("01", "오늘의 피드 컷", [["out/giro1.jpg", "out/giro2.jpg"]], ["레이스 배번 스타일", "안전핀 꽂은 **천 배번** · 분홍 라벨"]),
    ("02", "2025 말리아 로사", [[(GI + "Isaac_del_Toro_maglia_rosa.jpg", None)]], ["16스테이지, 분홍 저지의 **이삭 델 토로** (멕시코, UAE)", "이 해 최종 종합은 2위", "우승은 사이먼 예이츠"]),
    ("03", "핑크 군단", [[(GI + "GIRO4868_gruppo_maglia_rosa.jpg", None), (GI + "GIRO4875_gruppo_maglia_rosa.jpg", None)]], ["분홍 저지 주변 그룹 **그루포 말리아 로사**", "1등 옆에 붙어 가는 팀 동료들", "바람 막아 주고 지켜 주는 역할"]),
    ("04", "저지 4종과 트로피", [[(GI + "Jerseys,_Giro_d'Italia_2023_(53309564695).jpg", None), (GI + "Trofeo_Senza_Fine,_Giro_d'Italia_2023_(53309339173).jpg", None)]], ["시클라멘(포인트) · 하늘색(산악왕) · 분홍(종합) · 흰색(영 라이더)", "우승 트로피 **트로페오 센차 피네**", "= 끝없는 트로피, 나선형으로 빙글빙글"]),
  ],
  msg=["분홍 입었다고 놀리면", "**안 돼요**, 1등 옷임"],
  sources=["filip bossuyt  —  \"Isaac del Toro maglia rosa\", \"GIRO4868 gruppo maglia rosa\", \"GIRO4875 gruppo maglia rosa\"  (CC BY 2.0)", "Martino Photos  —  \"Jerseys, Giro d'Italia 2023 (53309564695)\", \"Trofeo Senza Fine, Giro d'Italia 2023 (53309339173)\"  (CC BY-SA 2.0)", "CC BY-SA 사진의 보정·편집본은 같은 라이선스로 공유합니다."],
  tags="#지로디탈리아 #giroditalia #magliarosa #말리아로사 #그랜드투어 #로드바이크 #자전거스타그램 #cycling"),

"12_flanders": dict(
  no="№12", title=["덜덜덜", "플랑드르 돌길"], sub="KOPPENBERG  ·  MUUR VAN GERAARDSBERGEN", date="2026.12.21",
  intro=["벨기에 플랑드르의 짧고 가파른 **돌길 언덕**", "봄 클래식 '투르 오브 플랜더스'(1913~)가", "줄줄이 넘어가는 길이에요"],
  sections=[
    ("01", "오늘의 피드 컷", [["out/vl1.jpg", "out/vl3.jpg"]], ["미니멀 세로쓰기 스타일", "크림 여백 · 벨기에 국기 막대 · **세로 글씨**"]),
    ("02", "코펜베르흐", [[(FL + "Koppenberg_hill_2.jpg", None)]], ["2009년 투르 오브 플랜더스의 코펜베르흐", "길이 약 600m · 최대 경사 약 **22%**", "노란 바탕 검은 사자, 플랑드르 깃발"]),
    ("03", "바닥 클로즈업", [[(FL + "Koppenberg_cobbles.jpg", None)]], ["현지 말로 돌길은 **카세이(kasseien)**", "이 위에서 페달 밟으면 핸들이 덜덜덜", "비 오면 미끄러워서 끌고 올라가기도"]),
    ("04", "헤라르츠베르현의 무르", [[(FL + "2021_LottoBelgiumTour_Muur_01.jpg", None), (FL + "Geraardsbergen_-_Muur_1.jpg", None)]], ["'무르(Muur)' = 벽, **카펠무르**라고도 불러요", "꼭대기에 작은 예배당이 있어서", "투르 오브 플랜더스의 상징 같은 언덕"]),
  ],
  msg=["엉덩이가 먼저", "**기억하는 길**"],
  sources=["Ctankcycles  —  \"Koppenberg hill 2\", \"Koppenberg cobbles\"  (CC BY-SA 3.0)", "Hoebele  —  \"2021 LottoBelgiumTour Muur 01\"  (CC BY-SA 4.0)", "LimoWreck  —  \"Geraardsbergen - Muur 1\"  (CC BY 2.5)", "CC BY-SA 사진의 보정·편집본은 같은 라이선스로 공유합니다."],
  tags="#투르오브플랜더스 #rondevanvlaanderen #koppenberg #코펜베르흐 #돌길 #cobbles #로드바이크 #자전거스타그램"),

"13_timetrial": dict(
  no="№13", title=["상대는 오직", "시계뿐"], sub="WORLDS ITT  ·  INNSBRUCK 2018  ·  WOMEN ELITE", date="2026.12.22",
  intro=["선수들이 한 명씩 출발해 혼자 달리는 **타임 트라이얼**", "드래프팅이 안 되는 진짜 실력 승부", "2018년 9월 25일, 오스트리아 인스브루크 세계선수권"],
  sections=[
    ("01", "오늘의 피드 컷", [["out/tt1.jpg", "out/tt2.jpg"]], ["스톱워치 기록판 스타일", "반투명 검은 패널 · **라임색 디지털 숫자**"]),
    ("02", "에어로 헬멧과 스킨수트", [[(TT + "Anna_van_der_Breggen_850_9105.jpg", None)]], ["네덜란드의 **안나 반 데르 브레헌**", "머리 뒤로 길게 빠진 에어로 헬멧", "몸에 딱 붙는 스킨수트"]),
    ("03", "디스크 휠", [[(TT + "Elisa_Longo_Borghini_850_8800.jpg", None)]], ["이탈리아의 **엘리자 롱고 보르기니**", "뒷바퀴가 꽉 막힌 디스크 휠", "바람을 덜 받게 만든 TT 전용 바퀴"]),
    ("04", "에어로 자세와 팀카", [[(TT + "Marlen_Reusser_850_9195.jpg", None), (TT + "annemiek_van_Vleuten_850_9385.jpg", None)]], ["왼쪽: 스위스의 마를렌 로이서, 에어로 바에 팔꿈치", "오른쪽: 이 대회 우승자 **안네미크 반 블뢰텐**", "뒤로 팀카와 카메라 모토가 졸졸"]),
  ],
  msg=["친구 없이 혼자 달리는 레이스", "상대는 **오직 시계**"],
  sources=["Granada  —  \"20180925 UCI Road World Championships Innsbruck Women Elite ITT\" Anna van der Breggen 850 9105, Elisa Longo Borghini 850 8800, Marlen Reusser 850 9195, annemiek van Vleuten 850 9385  (CC BY-SA 4.0)", "보정·편집 이미지도 CC BY-SA 4.0으로 공유합니다."],
  tags="#타임트라이얼 #timetrial #세계선수권 #innsbruck2018 #TT바이크 #로드바이크 #자전거스타그램 #cycling"),
}

EM = "dl15/"
GB = "dl16/Col_du_Galibier,_France_("
POSTS.update({
"14_merckx": dict(
  no="№14", title=["식인종의", "자전거 설계도"], sub="EDDY MERCKX  ·  THE CANNIBAL  ·  BELGIUM", date="2026.12.23",
  intro=["벨기에의 **에디 메르크스**, 별명은 '식인종'", "다 이기려고 해서 붙은 별명이에요", "투르 5회 · 지로 5회 우승의 전설"],
  sections=[
    ("01", "오늘의 피드 컷", [["out/em1.jpg", "out/em2.jpg"]], ["파란 설계도(블루프린트) 스타일", "모눈 · 치수선 · **도면 표제란**"]),
    ("02", "페마 스틸 자전거", [[(EM + "Faema_steel_racing_bike_used_by_Eddy_Merckx_(26068021782).jpg", None)]], ["메르크스가 탔던 **페마(Faema)** 레이싱 자전거", "페마는 이탈리아 커피 머신 회사", "1968~1970년 메르크스 팀의 스폰서"]),
    ("03", "7-일레븐 팀 자전거", [[(EM + "1989_7-Eleven_TEAM_-_Eddy_Merckx_1-10.JPG", None)]], ["은퇴 후 1980년에 세운 **에디 메르크스 사이클스**", "1989년 미국 프로팀 7-일레븐의 팀 자전거", "61cm 사이즈, 시리얼 A9816"]),
    ("04", "박물관의 트랙 자전거", [[(EM + "Wiemu12.jpg", None), (EM + "Wiemu24.jpg", None)]], ["벨기에 루셀라레 국립 자전거 박물관", "왼쪽 1984년, 오른쪽 1983년 (커먼즈 설명 기준)", "기어 하나 고정, **브레이크 없음**"]),
  ],
  msg=["다 이겨버려서", "별명이 **식인종**"],
  sources=["Ged Carroll  —  \"Faema steel racing bike used by Eddy Merckx (26068021782)\"  (CC BY 2.0)", "PD7400-pusher  —  \"1989 7-Eleven TEAM - Eddy Merckx 1-10\"  (Public domain)", "Nicola  —  \"Wiemu12\", \"Wiemu24\"  (CC BY-SA 3.0)", "CC BY-SA 사진의 보정·편집본은 같은 라이선스로 공유합니다."],
  tags="#에디메르크스 #eddymerckx #빈티지자전거 #트랙자전거 #클래식자전거 #로드바이크 #자전거스타그램 #cycling"),

"15_galibier": dict(
  no="№15", title=["눈 덮인 고개에서", "메리 크리스마스"], sub="COL DU GALIBIER  ·  2,642 m  ·  JOYEUX NOËL", date="2026.12.24",
  intro=["프랑스 알프스의 **콜 뒤 갈리비에**, 해발 2,642m", "1911년 투르 드 프랑스에 처음 등장", "겨울엔 눈 때문에 길이 닫혀요"],
  sections=[
    ("01", "오늘의 피드 컷", [["out/noel1.jpg", "out/noel3.jpg"]], ["눈 내리는 크리스마스 카드 스타일", "눈송이 · 빨간 라벨 · **김 서린 유리 카드**"]),
    ("02", "6월의 눈 벽", [[(GB + "7956779848).jpg", None), (GB + "7956881272).jpg", None)]], ["6월인데도 길가에 남은 **눈 벽**", "정상 쪽은 구름 속", "(눈송이는 크리스마스 꾸밈이에요)"]),
    ("03", "도로 위 응원 편지", [[(GB + "7956904430).jpg", None), (GB + "7956955794).jpg", None)]], ["'ALLEZ ANDY FRANK' + 룩셈부르크 국기", "슐렉 형제 응원, 2011년 18구간 **앤디 슐렉** 우승", "바닥엔 커다란 영국 국기도"]),
    ("04", "정상까지 8.7km", [[("dl16/Panneaux_cyclistes_et_C14_Col_du_Galibier_ouvert_au_Lautaret.jpg", None)]], ["라우타레 쪽 자전거 표지판", "지금 해발 2,060m · 다음 1km 평균 **5.3%**", "남은 거리 세면서 올라가요"]),
  ],
  msg=["다리는 산타한테", "**선물로** 달라고 하기"],
  sources=["Robbie Shade  —  \"Col du Galibier, France\" (7956779848), (7956881272), (7956904430), (7956955794)  (CC BY 2.0)", "Marc Mongenet  —  \"Panneaux cyclistes et C14 Col du Galibier ouvert au Lautaret\"  (CC BY-SA 4.0)", "CC BY-SA 사진의 보정·편집본은 같은 라이선스로 공유합니다."],
  tags="#갈리비에 #colgalibier #투르드프랑스 #알프스 #업힐 #메리크리스마스 #로드바이크 #자전거스타그램"),
})

SB = "dl17/Strade_Bianche-"
BR = "dl18/"
VX = "dl19/"
POSTS.update({
"16_strade": dict(
  no="№16", title=["하얀 자갈길", "스트라데 비안케"], sub="STRADE BIANCHE  ·  SIENA  ·  2022.03.05", date="2026.12.25",
  intro=["이탈리아 토스카나 시에나 근처, 매년 3월 초", "포장 안 된 하얀 자갈길 '스테라토'가 섞인 원데이 레이스", "2007년 시작, 에로이카에서 영감"],
  sections=[
    ("01", "오늘의 피드 컷", [["out/sb1.jpg", "out/sb4.jpg"]], ["레이스 입장권 티켓 스타일", "크림 종이 · 절취선 · **테라코타 테두리**"]),
    ("02", "흙먼지 속 펠로톤", [[(SB + "30_(51963366107).jpg", None)]], ["저 하얀 가루가 다 **자갈길 먼지**", "얼굴에 밀가루 뒤집어쓴 줄"]),
    ("03", "토스카나 시골길", [[(SB + "24_(51964654559).jpg", None), (SB + "25_(51964654379).jpg", None)]], ["시골집 옆 자갈길 내리막", "초록 밭 사이 **하얀 길**로 줄줄이"]),
    ("04", "결승은 시에나", [[(SB + "41_(51964370971).jpg", None)]], ["중세 도시 좁은 골목 오르막", "**피아차 델 캄포** 광장에서 끝나요", "2022년 우승은 타데이 포가차르"]),
  ],
  msg=["다음엔 흰 옷 말고", "**먼지색** 입고 가기"],
  sources=["Adrian Betteridge  —  \"Strade Bianche-30 (51963366107)\", \"-24 (51964654559)\", \"-25 (51964654379)\", \"-34 (51964928090)\", \"-41 (51964370971)\"  (CC BY 2.0)"],
  tags="#스트라데비안케 #stradebianche #토스카나 #시에나 #그래블 #원데이클래식 #로드바이크 #자전거스타그램"),
"17_brooks": dict(
  no="№17", title=["타면 탈수록", "내 것이 되는 안장"], sub="BROOKS ENGLAND  ·  LEATHER SADDLES", date="2026.12.28",
  intro=["가죽 안장의 대명사, 영국 **브룩스**", "두꺼운 소가죽을 철 프레임에 리벳으로 고정", "타면 탈수록 몸에 맞게 길들여져요"],
  sections=[
    ("01", "오늘의 피드 컷", [["out/br1.jpg", "out/br3.jpg"]], ["가죽 태그 스타일", "크림 바느질 · 황동 구멍 · **눌러 찍은 글씨**"]),
    ("02", "B17과 티타늄", [[(BR + "A_Brooks_Genuine_Leather_Saddle.jpg", None), (BR + "Brooks_B17-Titanium.jpg", None)]], ["상자째 새 **B17**, 스패너는 장력 볼트용", "레일까지 티타늄으로 가볍게"]),
    ("03", "리벳과 뒷면", [[(BR + "Brooks_Professional.jpg", None), (BR + "Brooks_saddle_underside.jpg", None)]], ["프로페셔널의 큼직한 **구리 리벳**", "뒤집으면 철 프레임 + 장력 볼트"]),
    ("04", "다 닳을 때까지", [[(BR + "Heinz_Stücke_-_verschlissene_Brooks-Sättel_(Glauchau_2015).jpg", None)]], ["여행가 **하인츠 슈튀케**가", "세계 여행 동안 다 닳도록 탄 안장들"]),
  ],
  msg=["처음 1,000km는", "**엉덩이가** 길들이는 중"],
  sources=["moto_club4ag (Flickr)  —  \"A Brooks Genuine Leather Saddle\"  (CC BY 2.0)", "OhWeh  —  \"Brooks B17-Titanium\"  (CC BY-SA 2.5)", "javelina_in_austin (Flickr)  —  \"Brooks Professional\"  (CC BY-SA 2.0)", "Qwfp  —  \"Brooks saddle underside\"  (CC BY-SA 3.0)", "malenki  —  \"Heinz Stücke - verschlissene Brooks-Sättel (Glauchau 2015)\"  (CC BY-SA 3.0)", "CC BY-SA 사진의 보정·편집본은 같은 라이선스로 공유합니다."],
  tags="#브룩스안장 #brookssaddle #가죽안장 #B17 #빈티지자전거 #클래식자전거 #로드바이크 #자전거스타그램"),
"18_ventoux": dict(
  no="№18", title=["바람의 산", "몽 방투"], sub="MONT VENTOUX  ·  1,909 m  ·  PROVENCE", date="2026.12.29",
  intro=["프랑스 프로방스, 정상 표지판 기준 **1,909m**", "나무 없는 하얀 돌산, '달 표면' 같은 풍경", "꼭대기 빨간·흰 탑이 트레이드마크"],
  sections=[
    ("01", "오늘의 피드 컷", [["out/vx1.jpg", "out/vx4.jpg"]], ["등고선 지도 스타일", "흰 등고선 · **▲ 표시** · 자간 넓은 라벨"]),
    ("02", "하얀 돌산 오르막", [[(VX + "160922-Ventoux-07.jpg", None)]], ["굽이굽이 올라가는 라이더들", "톰 심프슨 추모비 근처"]),
    ("03", "투르 드 프랑스 2025", [[(VX + "Tour_de_France_2025_Mont_Ventoux.jpg", None)]], ["16구간 방투 오르막", "빙에고르와 **노란 저지 포가차르**"]),
    ("04", "정상 인증샷", [[(VX + "Sommet_du_Ventoux.jpg", None)]], ["Sommet du Ventoux **1909 m**", "세 방향 하루에 다 오르면 '시글레'"]),
  ],
  msg=["바람 부는 날엔", "**내리막도** 페달 밟기"],
  sources=["Celeda  —  \"Sommet du Mont Ventoux au soleil couchant\"  (CC BY-SA 4.0)", "BlueBreezeWiki  —  \"160922-Ventoux-07\"  (CC BY-SA 3.0)", "Wompratte  —  \"Tour de France 2025 Mont Ventoux\"  (CC0)", "Ludovic Péron  —  \"Mini borne routière, Cinglés du Mont Ventoux\"  (CC BY-SA 4.0)", "Sdo216  —  \"Sommet du Ventoux\"  (CC BY-SA 4.0)", "CC BY-SA 사진의 보정·편집본은 같은 라이선스로 공유합니다."],
  tags="#몽방투 #montventoux #투르드프랑스 #프로방스 #업힐 #등산라이딩 #로드바이크 #자전거스타그램"),
})

if __name__ == "__main__":
    posts.POSTS.update(POSTS)
    for k in sys.argv[2:] or list(POSTS):
        posts.build(k, f"{sys.argv[1]}/blog_{k}.jpg"); print("ok", k)
