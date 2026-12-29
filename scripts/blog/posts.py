import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blog import Page

TAGS0 = "#로드바이크 #자전거스타그램 #라이딩 #로드자전거 #cycling #roadbike"

POSTS = {
"01_tourmalet": dict(
  no="№01", title=["투르말레를 넘는", "무지개 소매"], sub="COL DU TOURMALET  ·  TOUR DE FRANCE 2023", date="2026.12.09",
  intro=["프랑스 피레네 산맥에서 가장 높은 포장 고개", "**해발 2,115m** 콜 뒤 투르말레", "그 오르막을 넘어가는 프로 선수를 만났어요"],
  sections=[
    ("01", "오늘의 피드 컷", [["out/bike1.jpg"]], ["레이스 포스터처럼 꾸민 인스타 피드 컷", "고도 배지와 굵은 이탤릭 제목으로 **속도감** 있게"]),
    ("02", "전설의 고개", [[("dl/Mads_Pedersen_in_Tourmalet.jpg", None)]], ["1910년 처음 등장한 뒤", "투르 드 프랑스에서 **가장 많이 오른** 전설의 오르막", "2023년 6구간, 피레네 첫 산악 결전의 날이에요"]),
    ("03", "무지개 줄의 주인", [[("dl/Mads_Pedersen_in_Tourmalet.jpg", (0.22, 0.12, 0.68, 0.55))]], ["Lidl-Trek 팀 **매즈 페데르센**", "소매 끝 무지개 줄은 2019년 도로 세계 챔피언의 표시", "이 대회 8구간에선 스테이지 우승까지!"]),
    ("04", "자전거 구경", [[("dl/Mads_Pedersen_in_Tourmalet.jpg", (0.12, 0.5, 0.88, 0.86))]], ["트렉(TREK) 에어로 로드바이크", "본트래거 에올러스 **딥림 카본 휠**", "디스크 브레이크 + 일체형 에어로 핸들바"]),
  ],
  msg=["오르막을 이렇게 빨리 오르면", "**반칙** 아닌가요?"],
  sources=["Shougissime  —  \"Mads Pedersen in Tourmalet.jpg\"  (CC BY-SA 4.0)", "보정·편집 이미지도 CC BY-SA 4.0으로 공유합니다."],
  tags=TAGS0 + " #투르드프랑스 #투르말레"),

"02_brompton": dict(
  no="№02", title=["작은 바퀴로", "방투산 정상까지"], sub="BROMPTON  ·  MONT VENTOUX  ·  TGV", date="2026.12.09",
  intro=["1975년 영국 런던에서 앤드루 리치가 설계한", "**접이식 자전거 브롬톤**", "기차 타고 와서 산까지 오른 여행 기록이에요"],
  sections=[
    ("01", "오늘의 피드 컷", [["out/bromp1.jpg", "out/bromp2.jpg"]], ["여행 일기장 스타일로 만든 3장짜리 캐러셀", "크림 종이 · 마스킹 테이프 · 도장"]),
    ("02", "방투산 정상", [[("dl2/Brompton_ventoux.JPG", None)]], ["해발 **1,910m**, 프로방스의 거인", "투르 드 프랑스 단골 업힐을 브롬톤 S6L로!", "앞 체인링을 34/54로 바꿔 오르막용 세팅"]),
    ("03", "접으면 요만큼", [[("dl2/Brompton_bicycle_folded.jpg", None)]], ["뒤 삼각형 → 프레임 → 핸들, **3단 접기**", "접은 크기 약 58.5 × 56.5 × 27cm", "현관 구석에도 트렁크에도 쏙"]),
    ("04", "아비뇽 TGV 승강장", [[("dl2/Brompton_tgv_avignon.JPG", None)]], ["접어서 기차에 같이 타는 게 **진짜 매력**", "아비뇽역에서 찍은 다음 날 방투산 정상", "기차 타고 와서 산 오르기 코스 완성"]),
  ],
  msg=["작다고 느린 게 아니다", "**브롬톤**은 여행 장비다"],
  sources=["Flurin  —  \"Brompton ventoux.JPG\", \"Brompton tgv avignon.JPG\"  (Public domain)", "Guy Chapman  —  \"Brompton bicycle folded.jpg\"  (Public domain)"],
  tags="#브롬톤 #brompton #미니벨로 #접이식자전거 #방투산 #자전거여행 #자전거스타그램"),

"03_colnago": dict(
  no="№03", title=["1975 콜나고 슈퍼", "반백 살 이탈리안"], sub="COLNAGO SUPER  ·  1975  ·  RESTORED", date="2026.12.10",
  intro=["1954년 에르네스토 콜나고가 이탈리아에서 시작한 브랜드", "클로버 마크의 **콜나고**", "50년 넘은 강철 프레임이 다시 반짝여요"],
  sections=[
    ("01", "오늘의 피드 컷", [["out/colnago.jpg"]], ["정비소 태그 + 스펙 시트 스타일", "타자기 글씨로 **부품 정보**를 정리했어요"]),
    ("02", "풀 프레임", [[("dl3/1975_Colnago_Super_(restored).jpg", (0.0, 0.18, 1.0, 0.72))]], ["이음새를 러그로 잇는 **클래식 강철 프레임**", "1972년 에디 메르크스의 아워 레코드 자전거도 콜나고", "갈색 가죽 안장 + 갈색 바테이프 조합"]),
    ("03", "디테일", [[("dl3/1975_Colnago_Super_(restored).jpg", (0.18, 0.2, 0.58, 0.48)), ("dl3/1975_Colnago_Super_(restored).jpg", (0.55, 0.22, 0.95, 0.5))]], ["왼쪽: 갈색 가죽 안장과 시트 러그", "오른쪽: 바테이프 감은 **드롭 핸들**", "도장은 캐나다 몬트리올 마리노니에서 다시"]),
  ],
  msg=["강철은 녹슬어도", "**클래식**은 녹슬지 않는다"],
  sources=["WulfsLayer42  —  \"1975 Colnago Super (restored).jpg\"  (CC BY-SA 4.0)", "보정·편집 이미지도 CC BY-SA 4.0으로 공유합니다."],
  tags="#콜나고 #colnago #빈티지자전거 #클래식자전거 #강철프레임 #로드바이크"),

"04_stelvio": dict(
  no="№04", title=["눈 벽을 뚫고", "스텔비오로"], sub="GIRO D'ITALIA 1965  ·  STAGE 20  ·  STELVIO", date="2026.12.11",
  intro=["1965년 6월 3일, 지로 디탈리아 제20구간", "정상으로 가는 길이 **눈에 파묻힌** 날", "선수들은 자전거를 들고 눈더미를 넘었어요"],
  sections=[
    ("01", "오늘의 피드 컷", [["out/stelvio.jpg"]], ["옛날 신문 1면 스타일", "흑백 사진 · 명조 활자 · **호외** 느낌"]),
    ("02", "그날의 사진", [[("dl4/Aldo_Moser,_Giro_d'Italia_1965.jpg", None)]], ["마이노(Maino) 팀 **알도 모세르**", "훗날 전설이 된 프란체스코 모세르의 형", "6월인데 눈 벽 사이로 행군 중"]),
    ("03", "스텔비오 고개", [[("dl4/Aldo_Moser,_Giro_d'Italia_1965.jpg", (0.42, 0.12, 0.8, 0.95))]], ["해발 **2,757m**, 알프스에서 두 번째로 높은 포장 고개", "북쪽 프라토 쪽 오르막에만 헤어핀 48개", "1965년, 대회 최고 지점의 영예 '치마 코피'가 생긴 해"]),
  ],
  msg=["강철 자전거에 울 저지로", "**이 눈길을**… 존경합니다"],
  sources=["Giorgio Lotti (Mondadori Publishers)  —  \"Aldo Moser, Giro d'Italia 1965.jpg\"", "(Public domain)"],
  tags="#지로디탈리아 #giroditalia #스텔비오 #stelvio #빈티지사이클링 #cyclinghistory"),

"05_sacalobra": dict(
  no="№05", title=["사 칼로브라", "스파게티 업힐"], sub="SA CALOBRA  ·  MALLORCA  ·  SPAIN", date="2026.12.12",
  intro=["스페인 마요르카 북쪽 트라문타나 산맥", "바닷가 마을로 내려가는 **유일한 도로**", "내려간 만큼 다시 올라와야 하는 게 함정"],
  sections=[
    ("01", "오늘의 피드 컷", [["out/calobra.jpg"]], ["운동 앱 코스 기록 카드 스타일", "거리 · 오르막 · 평균 경사를 **스탯 카드**로"]),
    ("02", "코스 전체", [[("dl5/Sa_Calobra,_Mallorca,_España_-_Flickr_-_pom'..jpg", None)]], ["거리 약 **9.4km** · 오르막 약 680m · 평균 약 7%", "(수치는 자료마다 조금씩 달라요)", "프로 팀들의 시즌 전 겨울 훈련지"]),
    ("03", "헤어핀 줄줄이", [[("dl5/Sa_Calobra,_Mallorca,_España_-_Flickr_-_pom'..jpg", (0.02, 0.62, 0.6, 0.98)), ("dl5/Sa_Calobra,_Mallorca,_España_-_Flickr_-_pom'..jpg", (0.5, 0.45, 0.98, 0.9))]], ["바위산을 깎아 만든 S자 커브", "길이 자기 위를 지나가는 **넥타이 매듭** 구간이 명물", "도로 위 작은 점들이 전부 라이더!"]),
  ],
  msg=["설계한 사람", "**스파게티** 먹다가 그린 거 맞죠?"],
  sources=["Pom' from France  —  \"Sa Calobra, Mallorca, España - Flickr - pom'.\"  (CC BY-SA 2.0)", "보정·편집 이미지도 CC BY-SA 2.0으로 공유합니다."],
  tags="#마요르카 #sacalobra #mallorca #업힐 #로드바이크 #자전거스타그램"),

"06_roubaix": dict(
  no="№06", title=["북쪽의 지옥", "진흙 풀코스"], sub="PARIS-ROUBAIX 2021  ·  GIANNI MOSCON", date="2026.12.14",
  intro=["1896년에 시작된 사이클링 5대 모뉴먼트", "돌길(파베) 위를 달리는 **파리-루베**", "2021년은 손꼽히는 진흙탕 레이스였어요"],
  sections=[
    ("01", "오늘의 피드 컷", [["out/roubaix.jpg"]], ["35mm 필름 한 컷 스타일", "필름 구멍과 **주황 각인**, 붓글씨 한 줄"]),
    ("02", "INEOS의 모스콘", [[("dl6/Paris-Roubaix_2021_KM39_Gianni_Moscon.jpg", None)]], ["코로나로 4월이 아닌 **10월**에 열린 대회", "모스콘은 혼자 앞서 달렸지만 펑크와 낙차로 4위", "우승은 첫 출전한 소니 콜브렐리"]),
    ("03", "진흙 아래 자전거", [[("dl6/Paris-Roubaix_2021_KM39_Gianni_Moscon.jpg", (0.12, 0.42, 0.75, 0.97))]], ["피나렐로 로드바이크", "디스크 브레이크 + **딥림 카본 휠**", "우승 트로피는 진짜 돌덩이(코블스톤)"]),
  ],
  msg=["세차 예약 시급합니다", "**사람도 자전거도**"],
  sources=["Felouch Kotek  —  \"Paris-Roubaix 2021 KM39 Gianni Moscon.jpg\"  (CC BY-SA 4.0)", "보정·편집 이미지도 CC BY-SA 4.0으로 공유합니다."],
  tags="#파리루베 #parisroubaix #클래식레이스 #로드바이크 #자전거스타그램"),

"07_campagnolo": dict(
  no="№07", title=["캄파뇰로", "변속기 전시회"], sub="CAMPAGNOLO  ·  DERAILLEUR COLLECTION", date="2026.12.15",
  intro=["1933년 이탈리아 비첸차에서 시작한 부품 회사", "퀵 릴리즈를 만든 **툴리오 캄파뇰로**", "오늘은 자전거 말고 변속기만 모았어요"],
  sections=[
    ("01", "오늘의 피드 컷", [["out/campy.jpg", "out/campy2.jpg"]], ["박물관 전시 스타일 4장 캐러셀", "작은 라벨과 **미술관 벽 액자**"]),
    ("02", "클래식 리어 디레일러", [[("dl7/Campagnolo_bowden_cable.jpg", None)]], ["레버를 당기면 케이블이 체인을 옆 기어로", "풀면 스프링이 반대로 돌려보내는 구조", "볼트의 BREV. INT. = **국제 특허**"]),
    ("03", "누오보 그란 스포르트", [[("dl7/Schaltwerk_C.jpg", None)]], ["몸통에 모델명이 큼직하게 새겨진 옛 디레일러", "볼트에는 **PATENT CAMPAGNOLO** 각인", "옆 나사는 체인이 너무 멀리 가지 않게 막는 조절 나사"]),
    ("04", "프론트 vs 전자식", [[("dl7/Deragliatore_frontale_lineare.jpg", None), ("dl7/Campagnolo_Record_EPS_Rear_Derailleur.jpg", None)]], ["왼쪽: 아래에서 당겨 직선으로 움직이는 프론트 디레일러", "오른쪽: 케이블 대신 전선과 모터, **레코드 EPS**", "은색 클래식과 카본 전자식의 차이!"]),
  ],
  msg=["케이블 한 줄로 기어를 바꾸는", "**작은 기계**의 역사"],
  sources=["Parrot of Doom  —  \"Campagnolo bowden cable\"  (CC BY-SA 4.0)", "Friedemann Wagner  —  \"Schaltwerk C\"  (CC BY-SA 3.0)", "A7N8X  —  \"Deragliatore frontale lineare\"  (CC BY-SA 4.0)", "AndrewDressel  —  \"Campagnolo Record EPS Rear Derailleur\"  (CC BY-SA 3.0)", "보정·편집 이미지도 각 원본과 같은 CC BY-SA로 공유합니다."],
  tags="#캄파뇰로 #campagnolo #자전거부품 #클래식자전거 #로드바이크"),
}

# ---- 2026-12-15: 쪼갠 중복 사진 대신 관련 사진으로 교체 ----
P = POSTS
P["01_tourmalet"]["sections"] = [
  ("01", "오늘의 피드 컷", [["out/bike1.jpg"]], ["레이스 포스터처럼 꾸민 인스타 피드 컷", "고도 배지와 굵은 이탤릭 제목으로 **속도감** 있게"]),
  ("02", "무지개 줄의 주인", [[("dl/Mads_Pedersen_in_Tourmalet.jpg", None)]], ["Lidl-Trek 팀 **매즈 페데르센**, 2023 투르 드 프랑스 6구간", "소매 끝 무지개 줄은 2019년 도로 세계 챔피언의 표시", "트렉 에어로 바이크 + 본트래거 에올러스 딥림 휠"]),
  ("03", "정상 표지판", [[("dl8/Col_du_Tourmalet_Panneau.jpg", None)]], ["정상에 서 있는 자전거 이정표", "표고차 1,265m · 오르막 16.9km · 평균 경사 **7.5%**", "(표지판에 적힌 한쪽 오르막 기준)"]),
  ("04", "피레네의 길", [[("dl8/00_0847_Col_du_Tourmalet_in_the_Pyrenees.jpg", None)]], ["D918 도로를 따라 구불구불 이어지는 고개", "1910년 처음 등장한 뒤 투르 드 프랑스에서", "**가장 많이 오른** 전설의 오르막"]),
]
P["01_tourmalet"]["sources"] = ["Shougissime  —  \"Mads Pedersen in Tourmalet.jpg\"  (CC BY-SA 4.0)", "René Hourdry  —  \"Col du Tourmalet Panneau.jpg\"  (CC BY-SA 4.0)", "W. Bulach  —  \"00 0847 Col du Tourmalet in the Pyrenees.jpg\"  (CC BY-SA 4.0)", "보정·편집 이미지도 CC BY-SA 4.0으로 공유합니다."]

P["03_colnago"]["sections"] = [
  ("01", "오늘의 피드 컷", [["out/colnago.jpg"]], ["정비소 태그 + 스펙 시트 스타일", "타자기 글씨로 **부품 정보**를 정리했어요"]),
  ("02", "1975 콜나고 슈퍼", [[("dl3/1975_Colnago_Super_(restored).jpg", (0.0, 0.18, 1.0, 0.72))]], ["러그로 이음새를 잇는 **클래식 강철 프레임**", "체인 쪽 체인스테이·드롭아웃은 크롬 도금", "도장은 캐나다 몬트리올 마리노니에서 다시"]),
  ("03", "맨 프레임", [[("dl8/Colango_bicycle_frame.jpg", None)]], ["부품을 다 떼어낸 빨간 콜나고 프레임", "탑튜브 · 다운튜브 · 시트튜브의 **다이아몬드** 구조", "자전거의 뼈대만 보면 이렇게 단순해요"]),
  ("04", "강철에서 카본으로", [[("dl8/Colnago_carbon_frame.JPG", (0.0, 0.1, 1.0, 0.85))]], ["요즘 콜나고는 카본 프레임", "헤드튜브의 **클로버(에이스 오브 클럽스)** 마크는 그대로", "1972년 메르크스의 아워 레코드 자전거도 콜나고"]),
]
P["03_colnago"]["sources"] = ["WulfsLayer42  —  \"1975 Colnago Super (restored).jpg\"  (CC BY-SA 4.0)", "Krzysztof Blachnicki  —  \"Colango bicycle frame.jpg\"  (CC BY-SA 3.0)", "Keanu @ no:wp  —  \"Colnago carbon frame.JPG\"  (CC BY-SA 3.0)", "보정·편집 이미지도 각 원본과 같은 CC BY-SA로 공유합니다."]

P["04_stelvio"]["sections"] = [
  ("01", "오늘의 피드 컷", [["out/stelvio.jpg"]], ["옛날 신문 1면 스타일", "흑백 사진 · 명조 활자 · **호외** 느낌"]),
  ("02", "그날의 사진", [[("dl4/Aldo_Moser,_Giro_d'Italia_1965.jpg", None)]], ["마이노(Maino) 팀 **알도 모세르**", "훗날 전설이 된 프란체스코 모세르의 형", "6월인데 눈 벽 사이로 행군 중"]),
  ("03", "48개의 헤어핀", [[("dl8/Stelvio_tornanti.JPG", None)]], ["눈이 녹은 여름의 스텔비오 북쪽(알토 아디제) 오르막", "해발 **2,757m**, 알프스에서 두 번째로 높은 포장 고개", "북쪽 오르막에만 헤어핀이 48개"]),
  ("04", "치마 코피", [[("dl8/Fausto_Coppi,_Tour_de_France_1952_05.jpg", (0.0, 0.0, 1.0, 0.8)), ("dl8/Fausto_Coppi_Stelvio.jpg", (0.0, 0.0, 1.0, 0.75))]], ["왼쪽: 1952년 투르 드 프랑스의 **파우스토 코피**", "오른쪽: 스텔비오 고개에 있는 코피 기념비", "지로의 최고 지점 영예 '치마 코피'는 그의 이름에서"]),
]
P["04_stelvio"]["sources"] = ["Giorgio Lotti (Mondadori Publishers)  —  \"Aldo Moser, Giro d'Italia 1965.jpg\"  (Public domain)", "Gabri80  —  \"Stelvio tornanti.JPG\"  (Public domain)", "J.D. Noske (Anefo)  —  \"Fausto Coppi, Tour de France 1952 05.jpg\"  (CC0)", "Andreas Stiasny  —  \"Fausto Coppi Stelvio.jpg\"  (CC BY-SA 3.0)", "CC BY-SA 사진의 보정·편집본은 같은 라이선스로 공유합니다."]

P["05_sacalobra"]["sections"] = [
  ("01", "오늘의 피드 컷", [["out/calobra.jpg"]], ["운동 앱 코스 기록 카드 스타일", "거리 · 오르막 · 평균 경사를 **스탯 카드**로"]),
  ("02", "코스 전체", [[("dl5/Sa_Calobra,_Mallorca,_España_-_Flickr_-_pom'..jpg", None)]], ["거리 약 **9.4km** · 오르막 약 680m · 평균 약 7%", "(수치는 자료마다 조금씩 달라요)", "도로 위 작은 점들이 전부 라이더!"]),
  ("03", "위에서 본 헤어핀", [[("dl5/Sa_Calobra_(2016.05.17).jpg", None)]], ["트라문타나 산맥 바위 사이로 내려가는 길", "바다까지 S자 커브가 **줄줄이**", "길이 자기 위를 지나가는 넥타이 매듭 구간이 명물"]),
  ("04", "길의 끝, 바다", [[("dl8/Port_de_Sa_Calobra,_Escorca,_Mallorca,_España.JPG", None), ("dl8/Cala_de_sa_Calobra_01.jpg", (0.1, 0.0, 0.9, 1.0))]], ["왼쪽: 길 끝의 작은 항구 **포르트 데 사 칼로브라**", "오른쪽: 토렌트 데 파레이스 하구로 가는 길", "내려온 만큼 다시 올라가야 하는 게 함정"]),
]
P["05_sacalobra"]["sources"] = ["Pom' from France  —  \"Sa Calobra, Mallorca, España - Flickr - pom'.\"  (CC BY-SA 2.0)", "Geir Hval  —  \"Sa Calobra (2016.05.17).jpg\"  (CC BY-SA 4.0)", "Lolagt  —  \"Port de Sa Calobra, Escorca, Mallorca, España.JPG\"  (CC BY-SA 3.0)", "Olaf Tausch  —  \"Cala de sa Calobra 01.jpg\"  (CC BY 3.0)", "보정·편집 이미지도 각 원본과 같은 라이선스로 공유합니다."]

P["06_roubaix"]["sections"] = [
  ("01", "오늘의 피드 컷", [["out/roubaix.jpg"]], ["35mm 필름 한 컷 스타일", "필름 구멍과 **주황 각인**, 붓글씨 한 줄"]),
  ("02", "INEOS의 모스콘", [[("dl6/Paris-Roubaix_2021_KM39_Gianni_Moscon.jpg", None)]], ["코로나로 4월이 아닌 **10월**에 열린 2021년 대회", "모스콘은 혼자 앞서 달렸지만 펑크와 낙차로 4위", "우승은 첫 출전한 소니 콜브렐리"]),
  ("03", "같은 날 같은 진흙", [[("dl6/Paris-Roubaix_2021_KM39_Greg_Van_Avermaet.jpg", None)]], ["같은 지점에서 찍힌 **그렉 반 아버마트**", "흰 저지가 진흙색이 된 2021년의 북쪽의 지옥", "사람도 자전거도 세차 필수"]),
  ("04", "마른 돌길의 파리-루베", [[("dl6/Paris-Roubaix_2024_secteur_12_groupe_de_chasse.jpg", None)]], ["2024년 대회, 12번 파베 구간의 추격 그룹", "날씨가 좋으면 진흙 대신 **먼지와 진동**", "우승 트로피는 진짜 돌덩이(코블스톤)"]),
]
P["06_roubaix"]["sources"] = ["Felouch Kotek  —  \"Paris-Roubaix 2021 KM39 Gianni Moscon.jpg\"  (CC BY-SA 4.0)", "Felouch Kotek  —  \"Paris-Roubaix 2021 KM39 Greg Van Avermaet.jpg\"  (CC BY-SA 4.0)", "Felouch Kotek  —  \"Paris-Roubaix 2024 secteur 12 groupe de chasse.jpg\"  (CC0)", "보정·편집 이미지도 원본과 같은 라이선스로 공유합니다."]

BLOCK_COLORS = [(255, 76, 20), (20, 150, 160), (222, 58, 128), (88, 86, 214)]


def build(key, out):
    import blog
    p = POSTS[key]
    # 10개 단위로 포인트 색 변경: №01~10 레이싱 오렌지, №11~20 틸, №21~30 마젠타 ...
    n = int(p["no"].lstrip("№")); blog.ACC = BLOCK_COLORS[min((n - 1) // 10, len(BLOCK_COLORS) - 1)]
    pg = Page()
    pg.header(p["no"], p["title"], p["sub"], p["date"])
    pg.text(p["intro"]); pg.divider()
    for num, title, photo_rows, lines in p["sections"]:
        pg.label(num, title)
        for row in photo_rows:
            pg.photos(row, maxh=880 if len(row) == 1 else 760)
        pg.text(lines); pg.divider()
    pg.footer(p["msg"], p["sources"], p["tags"])
    pg.save(out)

if __name__ == "__main__":
    keys = sys.argv[2:] or list(POSTS)
    for k in keys:
        build(k, f"{sys.argv[1]}/blog_{k}.jpg"); print("ok", k)
