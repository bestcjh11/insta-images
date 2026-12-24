"""블로그 '한번에 복사' 창 만들기:  python3 make_post.py post.json 출력폴더
버튼 3개: 제목 / 본문(글+사진이 긴 이미지 한 장) / 태그. 네이버 편집기는 사진이 든 HTML 붙여넣기를
거부하지만 클립보드 이미지는 받기 때문에 본문을 이미지 한 장으로 만든다. 태그는 태그 칸이 아니라 본문 맨 아래에 붙인다.
post.json: {"dir": "사진 폴더", "title": "...", "video": "파일명 또는 생략", "tags": "#a #b", "theme": {"bg","ink","point"},
            "sign": "― 서명", "body": [["img","1.jpg"],["h","소제목"],["p","글\\n둘째 줄"]]}"""
import base64, html, io, json, os, subprocess, sys
from PIL import Image, ImageOps

def uri(path):
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB"); im.thumbnail((1290, 1800))
    b = io.BytesIO(); im.save(b, "JPEG", quality=92)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()

def long_image(p, out, tmp):
    t = {"bg": "#fff4ec", "ink": "#4a2a26", "point": "#2c5ca6", **p.get("theme", {})}; e = html.escape; b = ""
    for k, v in p["body"]:
        if k == "img": b += f'<img src="{uri(os.path.join(p.get("dir", "."), v))}">'
        elif k in ("h", "p"): b += f"<{'h2' if k == 'h' else 'p'}>{e(v)}</{'h2' if k == 'h' else 'p'}>"
        else: sys.exit(f"모르는 본문 종류: {k}")
    if p.get("sign"): b += f'<p class="s">{e(p["sign"])}</p>'
    open(tmp, "w", encoding="utf-8").write(f'''<meta charset="utf-8"><style>*{{box-sizing:border-box;margin:0}}body{{width:860px;background:{t["bg"]};color:{t["ink"]};font-family:NanumSquareRound,"Noto Color Emoji",sans-serif;padding:40px 40px 56px;word-break:keep-all;text-align:center}}
img{{display:block;width:100%;border-radius:20px;margin:0 0 34px}}h2{{font-size:38px;font-weight:800;line-height:1.4;color:{t["point"]};margin:34px 0 26px}}p{{font-size:29px;line-height:1.75;white-space:pre-wrap;margin:0 0 34px}}.s{{font-weight:800;margin:10px 0 0}}</style>{b}''')
    js = "const{chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:860,height:900},deviceScaleFactor:1.5});await p.goto('file://'+process.argv[1]);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:process.argv[2],fullPage:true,type:'jpeg',quality:90});await b.close()})()"
    subprocess.run(["node", "-e", js, os.path.abspath(tmp), os.path.abspath(out)], check=True); os.remove(tmp)

PAGE = '''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>블로그 한번에 복사</title>
<meta name="claude:search" content="블로그 글을 한번에 복사하는 창. 제목, 글과 사진이 합쳐진 본문 이미지, 태그를 버튼으로 복사해 네이버 글쓰기에 붙여넣는다."><style>
html{color-scheme:light}*{box-sizing:border-box}body{font:16px/1.8 "Malgun Gothic","Apple SD Gothic Neo",sans-serif;max-width:760px;margin:0 auto;padding:24px 16px 60px;color:#222;background:#f4f5f7;word-break:keep-all}
section{background:#fff;border:1px solid #ddd;border-radius:10px;padding:16px 20px;margin:14px 0}header{display:flex;gap:12px;justify-content:space-between;align-items:center;margin-bottom:10px}header b{color:#444}
button{flex:none;background:#03c75a;color:#fff;border:0;border-radius:6px;min-height:44px;padding:0 22px;font:700 16px "Malgun Gothic","Apple SD Gothic Neo",sans-serif;cursor:pointer}button.done{background:#555}button.sub{background:#fff;color:#444;border:1px solid #bbb;font-size:14px;padding:0 14px}button:focus-visible{outline:3px solid #222;outline-offset:2px}
.x{white-space:pre-wrap;-webkit-user-select:all;user-select:all;cursor:pointer}[hidden]{display:none}img{width:100%;max-width:450px;display:block;margin:0 auto;border:1px solid #eee}.more{text-align:center;margin-top:14px}</style></head><body>
<section><b>사용법</b> 버튼을 누르고 네이버 글쓰기 화면에서 <b>Ctrl+V</b><br>태그는 태그 칸 말고 <b>본문 맨 아래 빈 줄</b>에 붙이세요. 버튼이 안 되면 글자를 한 번 누르고 Ctrl+C, 그림은 오른쪽 클릭 → 이미지 복사.</section>
@@BODY@@<script>
{const png=i=>new Promise(k=>{const c=document.createElement('canvas');c.width=i.naturalWidth;c.height=i.naturalHeight;c.getContext('2d').drawImage(i,0,0);c.toBlob(k,'image/png')});
const pic=document.querySelector('img');let ready;addEventListener('load',()=>ready=png(pic));
const copyText=t=>{let ok=false;const h=e=>{e.preventDefault();e.clipboardData.setData('text/plain',t);ok=true};document.addEventListener('copy',h);try{document.execCommand('copy')}catch(_){}document.removeEventListener('copy',h);return ok};
document.querySelectorAll('button').forEach(b=>{const old=b.textContent;let timer;b.onclick=async()=>{let ok=false;
if(b.dataset.t){const t=document.getElementById(b.dataset.t).textContent;ok=copyText(t);if(!ok)try{await navigator.clipboard.writeText(t);ok=true}catch(_){}}
else try{await navigator.clipboard.write([new ClipboardItem({'image/png':ready||png(pic)})]);ok=true}catch(_){}
b.textContent=ok?'복사됨 ✓ 이제 Ctrl+V':b.dataset.t?'글자를 누르고 Ctrl+C':'그림 오른쪽 클릭 → 이미지 복사';b.classList.toggle('done',ok);clearTimeout(timer);timer=setTimeout(()=>{b.textContent=old;b.classList.remove('done')},2500)}})}
</script></body></html>'''

def main(cfg, outdir):
    p = json.load(open(cfg, encoding="utf-8")); os.makedirs(outdir, exist_ok=True); e = html.escape
    img = os.path.join(outdir, "블로그_본문.jpg"); long_image(p, img, os.path.join(outdir, "_long.html"))
    w, h = Image.open(img).size
    if h > 16000: sys.exit(f"본문이 너무 길다({h}px). 사진이나 글을 줄인다.")
    data = "data:image/jpeg;base64," + base64.b64encode(open(img, "rb").read()).decode()
    tags = " ".join("#" + t.lstrip("#") for t in p["tags"].replace(",", " ").split() if t.lstrip("#"))
    plain = "\n\n".join(v for k, v in p["body"] if k != "img")
    sec = [f'<header><b>① 제목</b><button data-t="t">제목 복사</button></header><div class="x" id="t">{e(p["title"])}</div>']
    if p.get("video"): sec.append(f'<b>영상</b><br>글쓰기의 「동영상」 버튼으로 <b>{e(p["video"])}</b> 파일을 올리세요. 영상은 복사가 안 됩니다.')
    sec.append(f'<header><b>② 본문 (글+사진 한 장)</b><button data-i="1">본문 복사</button></header><img alt="블로그 본문" src="{data}"><div class="more"><button class="sub" data-t="p">글자만 복사 (검색용)</button></div><div id="p" hidden>{e(plain)}</div>')
    sec.append(f'<header><b>③ 태그 → 본문 맨 아래</b><button data-t="g">태그 복사</button></header><div class="x" id="g">{e(tags)}</div>')
    out = os.path.join(outdir, "블로그_한번에복사.html")
    open(out, "w", encoding="utf-8").write(PAGE.replace("@@BODY@@", "".join(f"<section>{s}</section>" for s in sec)))
    print("ok", out, f"본문 {w}x{h}")

if __name__ == "__main__": main(*sys.argv[1:3])
