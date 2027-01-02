#!/usr/bin/env python3
"""song.on.air 노래 게시물 만들기:  python3 -I scripts/song/make_song.py song.json 출력폴더
song.json 하나로 만드는 것 (형식은 example.json, 규칙은 docs/song_on_air.md):
  01.jpg ~ 0N.jpg   인스타 카드 1080x1350
  미리보기.jpg        카드를 나란히 놓은 확인용 그림
  caption.txt       인스타 캡션
  index.html        휴대폰용 페이지. 비공개 아티팩트로 올린다 (카드 저장, 캡션 복사, 블로그 복사, 가사 합치기)
글 안에서 **굵게**는 형광펜 강조, \\n은 줄바꿈."""
import base64, html, io, json, os, re, subprocess, sys, tempfile
from PIL import Image, ImageOps

FONT = 'NanumSquare,"Noto Sans CJK KR","Noto Color Emoji",sans-serif'
THEME = {"bg": "#eef5fb", "ink": "#17305a", "sub": "#5f7694", "accent": "#1f5fbf", "accent2": "#ffd05c",
         "cover_bg": "linear-gradient(180deg,#d9ecfa 0%,#9fcaec 50%,#5b97d6 100%)", "end_bg": "#1b468c"}
NEED = ["title", "artist", "meta", "hook", "cover", "credit", "sections", "quote", "caption"]
SHOT = """const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const [src,out,w,h,s] of JSON.parse(process.argv[1])){const p=await b.newPage({viewport:{width:w,height:h||800},deviceScaleFactor:s});
await p.goto('file://'+src);await p.evaluate(()=>document.fonts.ready);
const bad=await p.evaluate(()=>[...document.querySelectorAll('.fit')].filter(e=>e.scrollHeight>e.clientHeight+2||e.scrollWidth>e.clientWidth+2).length);
if(bad){console.error('글이 카드 밖으로 넘칩니다: '+out);process.exitCode=3}
await p.screenshot({path:out,fullPage:!h,type:'jpeg',quality:93});await p.close()}await b.close()})()"""


def t(s):
    return re.sub(r"\*\*(.+?)\*\*", r'<span class="k">\1</span>', html.escape(s)).replace("\n", "<br>")


def uri(path, size=None):
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    if size: im.thumbnail(size)
    b = io.BytesIO(); im.save(b, "JPEG", quality=92)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode(), im.size


def css(c):
    return f'''*{{box-sizing:border-box;margin:0}}body{{font-family:{FONT};color:{c["ink"]};background:{c["bg"]};word-break:keep-all}}
.k{{font-weight:800;background:linear-gradient(transparent 62%,{c["accent2"]}88 62%)}}.disc{{position:absolute;border-radius:50%;background:radial-gradient(circle,{c["accent"]} 0 25%,transparent 25.5%),repeating-radial-gradient(circle,#2b2826 0 3px,#3a3633 3px 6px);box-shadow:0 12px 30px #0003}}
.jacket{{position:absolute;object-fit:cover;box-shadow:0 12px 30px #0004}}.bar{{height:8px;border-radius:4px;background:linear-gradient(90deg,{c["accent"]} 62%,#eee3d8 62%)}}'''


def player(s, c, cover, wide, n):
    jw, jh, jx, dx = (700, 394, 40, 420) if wide else (470, 470, 70, 320)
    d = jh
    return f'''<div style="position:absolute;inset:0;background:{c["cover_bg"]}"></div>
<div class="a" style="top:72px;right:84px;font-size:26px;letter-spacing:3px">SWIPE →</div>
<div class="a c" style="top:120px"><span style="border:2px solid;border-radius:40px;padding:10px 26px;font-size:26px;letter-spacing:6px;color:{c["accent"]}">{t(s.get("kicker", "오늘, 이 노래"))}</span></div>
<div class="a c fit" style="top:186px;font-size:34px;height:56px;line-height:56px;white-space:nowrap">{t(s["hook"])}</div>
<div class="a" style="left:70px;right:70px;top:269px;height:875px;border-radius:36px;background:#fff;box-shadow:0 20px 50px #0002">
<div style="position:absolute;left:50px;top:{46 if not wide else 84}px;width:840px;height:{jh}px"><div class="disc" style="left:{dx}px;top:0;width:{d}px;height:{d}px"></div><img class="jacket" style="left:{jx}px;top:0;width:{jw}px;height:{jh}px;border-radius:12px" src="{cover}"></div>
<div class="fit" style="position:absolute;left:50px;right:50px;top:534px;height:96px;line-height:96px;font-size:{min(70, int(800 / max(7, len(s["title"])) * 1.15))}px;font-weight:800;white-space:nowrap">{t(s["title"])}</div>
<div style="position:absolute;left:50px;top:640px;font-size:36px;color:{c["accent"]}">{t(s["artist"])}</div>
<div style="position:absolute;left:50px;top:704px;font-size:28px;color:{c["sub"]}">{t(s["meta"])}</div>
<div class="bar" style="position:absolute;left:50px;right:50px;top:767px"></div>
<svg style="position:absolute;left:320px;top:798px" width="300" height="34" fill="{c["sub"]}"><path d="M26 4v26L0 17zM66 4v26L40 17zM130 6h9v22h-9zM153 6h9v22h-9zM230 4v26l26-13zM270 4v26l26-13z"/></svg></div>
<div class="a c" style="top:1164px;font-size:20px">{t(s["credit"])}</div>'''


def cards(s, c, cover, wide):
    out = [player(s, c, cover, wide, 1)]
    for i, x in enumerate(s["sections"], 1):
        if x.get("blog_only"): continue
        items = "".join(f'<div style="background:#fff;border-radius:14px;border-left:8px solid {c["accent2"]};padding:26px 32px;margin-top:22px"><div style="font-size:24px;letter-spacing:2px;color:{c["sub"]};margin-bottom:8px">{t(i[-2])}</div><div style="font-size:35px;line-height:1.4">{t(i[-1])}</div></div>' for i in x.get("items", []))
        no = len(out)
        out.append(f'''<div class="a" style="left:80px;right:80px;top:84px;display:flex;gap:20px;align-items:center"><span style="background:{c["accent"]};color:#fff;border-radius:40px;padding:8px 24px;font-size:30px;font-weight:800">{no:02d}</span><b style="font-size:48px;font-weight:800">{t(x["head"])}</b></div>
<div class="a fit" style="left:80px;right:80px;top:200px;height:1010px;display:flex;flex-direction:column;justify-content:safe center"><div style="font-size:39px;line-height:1.7;margin-bottom:14px">{t(x.get("card_text") or x["text"])}</div>{items}</div>''')
    q = s["quote"]
    out.append(f'''<div class="a c fit" style="top:200px;left:60px;right:60px;height:950px;display:flex;flex-direction:column;justify-content:center"><div style="font:800 150px/1 Georgia,serif;height:100px;color:{c["accent"]}55">“</div><div style="font-size:60px;font-weight:800;line-height:1.55;color:{c["accent"]}">{t(q["text"])}</div><div style="font-size:33px;line-height:1.6;margin-top:36px;color:{c["sub"]}">{t(q.get("sub", ""))}</div></div>''')
    blog = bool(s.get("blog"))
    head, pill = ("더 자세한 이야기는\n블로그에서", "네이버 블로그 wooinpapa") if blog else ("다음 노래도\n같이 들어요", "@song.on.air")
    sub = s.get("end") or ("노래와 이야기는\n블로그에 함께 올려 둘게요" if blog else "신청곡·추천곡은\nDM으로 보내 주세요")
    out.append(f'''<div style="position:absolute;inset:0;background:{c["end_bg"]}"></div><div class="a c" style="top:400px;color:#fff"><div style="font-size:72px;font-weight:800;line-height:1.3">{t(head)}</div><div style="font-size:36px;line-height:1.8;margin:34px 0 46px">{t(sub)}</div><span style="background:#fff;color:{c["end_bg"]};border-radius:60px;padding:24px 50px;font-size:36px;font-weight:800">{pill}</span></div>''')
    n = len(out)
    return [f'<!DOCTYPE html><meta charset="utf-8"><style>{css(c)}body{{width:1080px;height:1350px;position:relative;overflow:hidden}}.a{{position:absolute}}.c{{left:0;right:0;text-align:center}}</style>{b}<div class="a" style="left:80px;right:82px;bottom:42px;display:flex;justify-content:space-between;font-size:26px;letter-spacing:1px;{"color:#fff" if i == n else ""}"><span>@song.on.air</span><span>{i}/{n}</span></div>' for i, b in enumerate(out, 1)]


def blog_halves(s, c, cover, wide):
    b = s["blog"]; st = f'''{css(c)}body{{width:860px;font-size:25px;line-height:1.75}}.s{{padding:0 60px;margin-top:64px}}h2{{display:flex;gap:16px;align-items:center;font-size:35px;font-weight:800;margin-bottom:20px}}h2 i{{font-style:normal;background:{c["accent"]};color:#fff;border-radius:40px;padding:2px 18px;font-size:23px}}
.f{{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:20px}}.f div{{background:#fff;border-left:4px solid {c["accent2"]};border-radius:6px;padding:16px 20px;font-size:22px;line-height:1.5}}.f b{{display:block;font-weight:400;font-size:17px;letter-spacing:2px;color:{c["sub"]}}}
.e{{display:flex;gap:26px;align-items:center;background:#fff;border-radius:16px;padding:24px 30px;margin-top:16px;line-height:1.6}}.e u{{text-decoration:none;font-size:44px}}.e b{{display:block;font-size:19px;color:{c["accent"]}}}.small{{color:{c["sub"]};font-size:19px;line-height:1.7}}'''
    jw = 300 if wide else 250; jh = 169 if wide else 250
    head = f'''<div style="background:linear-gradient({c["accent"]}44,transparent);text-align:center;padding:70px 40px 50px"><span style="border:2px solid {c["accent"]};color:{c["accent"]};border-radius:30px;padding:6px 24px;font-size:19px;letter-spacing:5px">{t(s.get("kicker", "오늘, 이 노래"))}</span><div style="margin-top:24px">{t(s["hook"])}</div><div style="font-size:60px;line-height:1.3;font-weight:800">{t(s["title"])}</div><div>{t(s["artist"])}</div></div>
<div style="margin:0 60px;background:#fff;border-radius:20px;padding:34px;display:flex;gap:30px;align-items:center;box-shadow:0 10px 30px #0001"><div style="position:relative;flex:none;width:{jw + 90}px;height:{jh}px"><div class="disc" style="right:0;top:0;width:{jh}px;height:{jh}px"></div><img class="jacket" style="left:0;top:0;width:{jw}px;height:{jh}px;border-radius:6px" src="{cover}"></div><div style="flex:1;line-height:1.5"><b style="font-size:31px;font-weight:800">{t(s["title"])}</b><div style="color:{c["accent"]}">{t(s["artist"])}</div><div class="small" style="margin:12px 0 18px">{t(s["meta"]).replace(" · ", "<br>")}</div><div class="bar"></div></div></div>
<div class="small" style="text-align:right;padding:10px 62px">{t(s["credit"])}</div>'''
    lyr = f'''<div class="s" style="margin-top:34px;padding-bottom:20px"><h2><i>♪</i>가사</h2><div class="small">{t(b.get("lyric_credit", "가사 출처 멜론"))}</div></div>'''
    body = ""
    for i, x in enumerate(s["sections"], 1):
        scenes = any(len(z) == 3 for z in x.get("items", []))
        it = "".join(f'<div class="e"><u>{t(z[0])}</u><div><b>{t(z[1])}</b>{t(z[2])}</div></div>' if len(z) == 3 else f"<div><b>{t(z[0])}</b>{t(z[1])}</div>" for z in x.get("items", []))
        body += f'<div class="s"><h2><i>{i:02d}</i>{t(x["head"])}</h2><div>{t(x["text"])}</div>{it if scenes else f"""<div class="f">{it}</div>""" if it else ""}</div>'
    q = s["quote"]
    body += f'''<div class="s"><div style="background:#fff;border:2px dashed {c["accent"]}88;border-radius:16px;text-align:center;padding:34px"><div style="font-size:31px;font-weight:800;color:{c["accent"]}">{t(q["text"])}</div><div class="small">{t(q.get("sub", ""))}</div></div></div>'''
    if s.get("youtube"): body += f'''<div class="s"><div style="background:{c["accent"]};color:#fff;border-radius:50px;text-align:center;padding:24px"><b style="font-size:28px;font-weight:800">▶ 아래 영상으로 바로 들어 보세요</b><div style="font-size:19px">{t(b.get("listen", "유튜브"))} ↓</div></div></div>'''
    body += f'''<div class="s" style="text-align:center">{t(b.get("closing", "오늘 이 노래 한 곡 들어 보세요 🎶"))}</div><div class="s" style="margin-top:34px;text-align:right;color:{c["accent"]};font-weight:800">― wooinpapa의 플레이리스트 🎧</div><div class="s small" style="margin-top:34px;padding-bottom:60px"><div style="border-top:1px solid {c["sub"]}55;padding-top:18px"><b>출처</b><br>{t(chr(10).join(b.get("sources", [])))}</div></div>'''
    w = lambda x: f'<!DOCTYPE html><meta charset="utf-8"><style>{st}</style>{x}'
    return w(head + lyr), w(body), w(head + body)


def page(s, c, imgs, halves):
    tpl = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "page.html"), encoding="utf-8").read()
    b = s.get("blog") or {}; e = html.escape
    data = {"slug": s.get("slug") or s["title"], "ink": c["ink"], "bg": c["bg"], "font": "sans-serif"}
    rep = {"TITLE": e(s["title"]), "ARTIST": e(s["artist"]), "BG": c["bg"], "INK": c["ink"], "SUB": c["sub"], "ACC": c["accent"], "END": c["end_bg"],
           "CARDS": "".join(f'<figure><img src="{u}" alt="인스타 카드 {i}"><figcaption>{i} / {len(imgs)}</figcaption></figure>' for i, u in enumerate(imgs, 1)),
           "CAPTION": e(s["caption"]), "DATA": json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")}
    if b:
        rep |= {"BTITLE": e(b["title"]), "TAGS": e(b["tags"]), "TOP": halves[0], "BOTTOM": halves[1], "WHOLE": halves[2], "YT": e(s.get("youtube", ""), True),
                "MELON": e(s.get("melon") or "https://www.melon.com/", True)}
        if not s.get("youtube"): tpl = re.sub(r"<!--YT-->.*?<!--/YT-->", "", tpl, flags=re.S)
    else: tpl = re.sub(r"<!--BLOG-->.*?<!--/BLOG-->", "", tpl, flags=re.S)
    if s.get("posted"): tpl = re.sub(r"<!--INSTA-->.*?<!--/INSTA-->", "", tpl, flags=re.S)
    return re.sub(r"@@(\w+)@@", lambda m: rep[m[1]], tpl)


def main(cfg, out):
    s = json.load(open(cfg, encoding="utf-8")); miss = [k for k in NEED if not s.get(k)]
    if miss: sys.exit("song.json에 빠진 값: " + ", ".join(miss))
    tags = re.findall(r"#\S+", s["caption"])
    if len(tags) != 5: print(f"주의: 캡션 해시태그가 {len(tags)}개예요 (기본 5개)")
    if re.search(r"https?://", s["caption"]): sys.exit("캡션에 URL을 넣지 않는다 (계정 제한 위험)")
    c = {**THEME, **s.get("theme", {})}; os.makedirs(out, exist_ok=True); out = os.path.abspath(out)
    cover, (w, h) = uri(os.path.join(os.path.dirname(os.path.abspath(cfg)), s["cover"]), (1400, 1400)); wide = w / h > 1.25
    if max(w, h) < 470: print(f"주의: 표지가 작아요 ({w}x{h})")
    with tempfile.TemporaryDirectory() as tmp:
        jobs = []
        def add(name, doc, dst, *a):
            p = os.path.join(tmp, name + ".html"); open(p, "w", encoding="utf-8").write(doc); jobs.append([p, dst, *a])
        docs = cards(s, c, cover, wide)
        for i, d in enumerate(docs, 1): add(f"c{i}", d, os.path.join(out, f"{i:02d}.jpg"), 1080, 1350, 1)
        if s.get("blog"):
            for n, d in zip(("top", "bottom", "whole"), blog_halves(s, c, cover, wide)): add(n, d, os.path.join(tmp, n + ".jpg"), 860, 0, 1.25)
        r = subprocess.run(["node", "-e", SHOT, json.dumps(jobs)])
        if r.returncode: sys.exit("그림 만들기 실패 (위 메시지 확인)")
        files = [os.path.join(out, f"{i:02d}.jpg") for i in range(1, len(docs) + 1)]
        halves = [uri(os.path.join(tmp, n + ".jpg"))[0] for n in ("top", "bottom", "whole")] if s.get("blog") else []
        open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(page(s, c, [uri(f)[0] for f in files], halves))
    open(os.path.join(out, "caption.txt"), "w", encoding="utf-8").write(s["caption"])
    sheet = Image.new("RGB", (len(files) * 440 + 20, 560), "white")
    for i, f in enumerate(files): sheet.paste(Image.open(f).resize((420, 525)), (20 + i * 440, 18))
    sheet.save(os.path.join(out, "미리보기.jpg"), quality=90)
    print(f"완료: 카드 {len(files)}장, 캡션, 휴대폰용 페이지 → {out}")


if __name__ == "__main__":
    if len(sys.argv) != 3: sys.exit(__doc__)
    main(*sys.argv[1:])
