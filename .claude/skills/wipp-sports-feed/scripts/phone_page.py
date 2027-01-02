"""폰에서 올리는 페이지: python3 -I phone_page.py page.json out.html
page.json: {"title":"12/24 최가온","cards":["01.jpg",...],"caption":"caption.txt","blog":{"image":"long.jpg","title":"...","tags":"#..."}}
경로는 page.json 기준. blog는 없어도 된다."""
import base64, html, json, os, sys
from PIL import Image
P = json.load(open(sys.argv[1])); D = os.path.dirname(os.path.abspath(sys.argv[1])); J = lambda f: os.path.join(D, f)
E = html.escape; img = lambda f: "data:image/jpeg;base64," + base64.b64encode(open(J(f), "rb").read()).decode()
cap = open(J(P["caption"]), encoding="utf-8").read().strip()
if len(P["cards"]) > 10: sys.exit("카드는 10장까지")
for f in P["cards"]:
    if Image.open(J(f)).size != (1080, 1350): sys.exit(f"1080x1350이 아님: {f}")
if "http" in cap or "www." in cap: sys.exit("캡션에 URL이 있음 (계정 제한 위험)")
if len(cap) > 2200 or cap.count("#") > 30: sys.exit("캡션이 인스타 한도(2200자, 해시태그 30개)를 넘음")
n = len(P["cards"])
cards = "".join(f'<figure><img src="{img(f)}" alt="카드 {i}"><figcaption>{i} / {n}</figcaption></figure>' for i, f in enumerate(P["cards"], 1))
copy = lambda i, label, t: f'<button data-for="{i}">{label}</button><pre id="{i}">{E(t)}</pre>'
b = P.get("blog"); blog = "" if not b else f"""<section><h2>네이버 블로그</h2><ol>
<li>제목을 복사해 제목 칸에 붙여넣기{copy("bt", "제목 복사", b["title"])}</li>
<li>긴 이미지를 꾹 눌러 저장하고 본문에 사진으로 넣기<img class="long" src="{img(b["image"])}" alt="블로그 본문 이미지"></li>
<li>태그를 복사해 본문 맨 아래에 붙여넣기{copy("tg", "태그 복사", b["tags"])}</li></ol></section>"""
open(sys.argv[2], "w", encoding="utf-8").write(f"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(P["title"])}</title><meta name="claude:search" content="인스타그램 카드 이미지를 저장하고 캡션을 복사해 폰에서 직접 올리는 페이지. 카드 이미지와 복사 버튼이 순서대로 있다.">
<style>:root{{color-scheme:light dark;--bg:light-dark(#fff,#0b1726);--ink:light-dark(#10223a,#eef4fa);--soft:light-dark(#e6f3fb,#16283d)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 "Apple SD Gothic Neo","Noto Sans KR",sans-serif;word-break:keep-all}}
header{{background:#4fb3e8;color:#10223a;padding:28px 20px}}h1{{margin:0;font-size:32px;line-height:1.15}}header p{{margin:8px 0 0}}
section{{padding:24px 20px;max-width:720px;margin:auto}}h2{{font-size:24px;margin:0 0 12px}}ol{{padding-left:22px;margin:0}}li{{margin-bottom:24px}}
.row{{display:flex;gap:10px;overflow-x:auto;scroll-snap-type:x mandatory;margin:12px 0}}figure{{flex:0 0 82%;margin:0;scroll-snap-align:start}}
img{{width:100%;display:block;-webkit-touch-callout:default;user-select:auto}}figcaption{{text-align:center;font-size:14px;padding:6px}}
.long{{margin-top:10px}}button{{display:block;width:100%;min-height:52px;margin:10px 0;border:0;border-radius:10px;background:#ff7a1a;color:#10223a;font-family:inherit;font-size:17px;font-weight:700}}
button:focus-visible{{outline:3px solid #4fb3e8;outline-offset:2px}}pre{{margin:0;padding:14px;background:var(--soft);white-space:pre-wrap;overflow-wrap:anywhere;font-family:inherit;font-size:15px;user-select:text}}</style></head>
<body><header><h1>{E(P["title"])}</h1><p>wipp.sports · 카드 {n}장</p></header>
<section><h2>인스타그램</h2><ol><li>카드를 한 장씩 꾹 눌러 「사진에 저장」. 옆으로 밀면 다음 장이 나와요.<div class="row" tabindex="0">{cards}</div></li>
<li>캡션 복사{copy("cap", "캡션 복사", cap)}</li>
<li>인스타 앱에서 계정이 <b>wipp.sports</b>인지 먼저 확인하고, 새 게시물 → 여러 장 선택 → 1번부터 순서대로 고르기 → 비율 4:5 → 캡션 붙여넣기 → 공유</li></ol></section>{blog}
<script>{{for(const b of document.querySelectorAll('button'))b.addEventListener('click',async()=>{{const p=document.getElementById(b.dataset.for),t=b.textContent;
try{{await navigator.clipboard.writeText(p.textContent);b.textContent='복사했어요'}}catch{{getSelection().selectAllChildren(p);b.textContent='글을 선택했어요. 복사를 눌러 주세요'}}
setTimeout(()=>b.textContent=t,2500)}})}}</script></body></html>""")
print(sys.argv[2], os.path.getsize(sys.argv[2]) // 1024, "KB")
