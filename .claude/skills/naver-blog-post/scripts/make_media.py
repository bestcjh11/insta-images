"""노래·사진으로 표지, 가사 카드, 가사 영상을 만든다.
  python3 make_media.py media.json images          표지·카드 JPG + 영상 장면 미리보기 sheet.jpg
  python3 make_media.py media.json video [wide|feed]   영상 mp4 (wide=블로그 16:9, feed=인스타 4:5)
설정 예시는 SKILL.md 참고. 필요: ffmpeg, node playwright, 나눔 폰트."""
import json, math, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageEnhance, ImageOps

THEMES = {  # 배경, 글자, 체크무늬 — 글자는 빨간색을 쓰지 않는다
    "berry": ("#fff0e6", "#4a2a26", "#d3232f"), "green": ("#dfeedd", "#1f4a30", "#3f7d52"),
    "gray": ("#e2e1e6", "#2b2a30", "#6b6a72"), "yellow": ("#f7e8a4", "#4a3a10", "#b98a5e"),
    "sky": ("#d3ebf6", "#154058", "#c2387c")}
POINT = "#2c5ca6"
FADE, COVER = 0.5, 3.0
def ging(c): return f'background:linear-gradient(90deg,{c}88 50%,transparent 50%) 0 0/24px 24px,linear-gradient({c}88 50%,transparent 50%) 0 0/24px 24px,#fff'
def paw(c): return f'<g fill="{c}"><path d="M0 -4C22 -4 40 22 34 38C28 52 12 42 0 42C-12 42 -28 52 -34 38C-40 22 -22 -4 0 -4Z"/><ellipse cx="-38" cy="-8" rx="11" ry="16" transform="rotate(-24 -38 -8)"/><ellipse cx="-15" cy="-30" rx="12" ry="17"/><ellipse cx="15" cy="-30" rx="12" ry="17"/><ellipse cx="38" cy="-8" rx="11" ry="16" transform="rotate(24 38 -8)"/></g>'
seeds=''.join(f'<ellipse cx="{x}" cy="{y}" rx="4" ry="6.5" fill="#ffe2a0"/>' for x,y in[(-32,-14),(0,-20),(32,-14),(-18,12),(18,12),(0,38),(-34,16),(34,16)])
ST=dict(berry='<path d="M0 78C-48 52 -66 6 -56 -24C-46 -50 -18 -48 0 -40C18 -48 46 -50 56 -24C66 6 48 52 0 78Z" fill="#d8242f"/>'+seeds+'<path d="M0 -34L-46 -44L-22 -54L-34 -76L-8 -62L4 -86L14 -60L40 -72L26 -52L48 -42Z" fill="#4a8b3c"/>',
daisy=''.join(f'<ellipse cx="0" cy="-42" rx="17" ry="32" fill="#fff" transform="rotate({a})"/>' for a in range(0,360,45))+'<circle r="23" fill="#f6bd2b"/>',
ball='<circle r="62" fill="#fff"/><path d="M-40 -47Q-8 0 -40 47M40 -47Q8 0 40 47" fill="none" stroke="#d8242f" stroke-width="5"/><path d="M-36 -26l16 -6M-28 -4h16M-36 20l16 6M36 -26l-16 -6M28 -4h-16M36 20l-16 6" stroke="#d8242f" stroke-width="5" stroke-linecap="round"/>',
leaf=''.join(f'<path d="M0 60Q{-46} 10 0 -70Q46 10 0 60Z" fill="{c}" transform="rotate({a}) translate(0 -18)"/>' for a,c in((-48,'#5a9a5c'),(46,'#3f7d52'),(0,'#77b26f'))),
flower=''.join(f'<ellipse cx="0" cy="-38" rx="25" ry="34" fill="#d6409a" transform="rotate({a})"/>' for a in range(0,360,72))+''.join(f'<path d="M0 0V-34" stroke="#fbd0e6" stroke-width="4" stroke-linecap="round" transform="rotate({a})"/>' for a in range(0,360,72))+'<circle r="9" fill="#ffe08a"/>')

def st(k, c, x, y, s, r):
    return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{paw(c) if k == "paw" else ST[k]}</g>'

def photo(item, ow, oh, out):
    """crop=[중심x, 중심y, 너비] (0~1 비율). bounds=[x0,y0,x1,y1] 밖은 절대 나오지 않는다(얼굴 가리기용)."""
    im = ImageOps.exif_transpose(Image.open(item["photo"])).convert("RGB"); W, H = im.size
    cx, cy, w = item.get("crop", [.5, .5, 1]); b = item.get("bounds", [0, 0, 1, 1])
    x0, y0, x1, y1 = b[0] * W, b[1] * H, b[2] * W, b[3] * H
    w = min(w * W, x1 - x0, (y1 - y0) * ow / oh); h = w * oh / ow
    x = min(max(cx * W - w / 2, x0), x1 - w); y = min(max(cy * H - h / 2, y0), y1 - h)
    im = im.crop((math.ceil(x), math.ceil(y), int(x + w), int(y + h))).resize((ow, oh), 3)
    lut = lambda k: [min(255, int((v + max(0, 90 - v) / 90 * 28 * min(v / 90, 1)) * k)) for v in range(256)]
    ImageEnhance.Color(im.point(lut(1.02) + lut(1) + lut(.98))).enhance(1.05).save(out, quality=95)

class Maker:
    def __init__(self, cfg):
        self.c = json.load(open(cfg, encoding="utf-8")); self.out = os.path.abspath(self.c["out"])
        self.t = os.path.join(self.out, "_work"); os.makedirs(self.t, exist_ok=True); self.pages = []

    def page(self, name, w, h, body, bg="transparent", scale=1):
        open(f"{self.t}/{name}.html", "w", encoding="utf-8").write(
            f'<meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}body{{width:{w}px;height:{h}px;overflow:hidden;position:relative;background:{bg};font-family:NanumSquareRound;word-break:keep-all}}.a{{position:absolute}}</style>{body}')
        self.pages.append([name, w, h, scale])

    def shoot(self):
        js = f"{self.t}/shot.js"
        open(js, "w").write("""const{chromium}=require('playwright');(async()=>{const b=await chromium.launch(),L=JSON.parse(process.argv[2]),d=process.argv[3];
const one=async()=>{for(let x;x=L.shift();){const[n,w,h,s]=x,p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:s});await p.goto('file://'+d+'/'+n+'.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:d+'/'+n+'.png',omitBackground:true});await p.close()}};
await Promise.all([one(),one(),one(),one()]);await b.close()})()""")
        subprocess.run(["node", js, json.dumps(self.pages), self.t], check=True); self.pages = []

    # ---------- 표지 ----------
    def cover(self, name, w, h, scale=1):
        t = self.c["title"]; cr = self.c.get("credit", ""); wide = w > h
        photo(self.c["cover"], 1500, 1500, f"{self.t}/cv.jpg")
        cx, cy, r = (w * .703, h / 2, h * .38) if wide else (w / 2, h * .607, w * .31)
        m = min(w, h) * .055
        sc = "".join(f'<circle cx="{cx + r * math.cos(2 * math.pi * k / 28):.1f}" cy="{cy + r * math.sin(2 * math.pi * k / 28):.1f}" r="{r * .122:.1f}" fill="#fff"/>' for k in range(28))
        room = (cx - r * 1.12 - w * .078 - 20) if wide else w - 2 * m - 60
        lines = t if wide else [t[0], " ".join(t[1:])]
        em = lambda s: sum(.55 if ch in " !?.,~" else .93 for ch in s)
        big = min(h * .14 if wide else w * .115, room / em(lines[0])); fs = min(h * .113 if wide else w * .08, *(room / em(x) for x in lines[1:])) if lines[1:] and lines[1] else big
        ti = f'<span style="color:{POINT};font-size:{big:.0f}px">{lines[0]}</span>' + "".join("<br>" + x for x in lines[1:] if x)
        pos = f"left:{w * .078}px;top:0;height:{h}px;display:flex;flex-direction:column;justify-content:center;white-space:nowrap" if wide else f"left:0;width:{w}px;top:{h * .083}px;text-align:center;white-space:nowrap"
        g = THEMES["berry"][2]; q = m * 1
        body = f'<div class=a style="inset:0;background:linear-gradient(90deg,{g}88 50%,transparent 50%) 0 0/{q}px {q}px,linear-gradient({g}88 50%,transparent 50%) 0 0/{q}px {q}px,#fff"></div><div class=a style="left:{m}px;top:{m}px;width:{w - 2 * m}px;height:{h - 2 * m}px;background:#fff0e6;border-radius:34px"></div>'
        body += f'<svg class=a style="left:0;top:0" width={w} height={h}>{sc}<circle cx="{cx}" cy="{cy}" r="{r * 1.03}" fill="#fff"/></svg><img class=a src=cv.jpg style="left:{cx - r}px;top:{cy - r}px;width:{2 * r}px;height:{2 * r}px;border-radius:50%">'
        crd = f'<div style="font-size:{min(w, h) * .038:.0f}px;letter-spacing:0;margin-top:14px">{cr}</div>'
        body += f'<div class=a style="{pos};font-weight:800;color:#4a2a26;font-size:{fs:.0f}px;line-height:1.32;letter-spacing:-.05em"><div>{ti}</div>{crd if wide else ""}</div>'
        if not wide: body += f'<div class=a style="left:0;width:{w}px;top:{h * .89}px;text-align:center;font-weight:700;color:#4a2a26">{crd}</div>'
        a, z = self.c["cover"].get("stickers", ["berry", "daisy"]); u = r / 410
        sk = st(a, g, cx - r * .97, cy + r * .78, 1.5 * u, -14) + st(z, g, cx - r * .68, cy + r * .98, 1.1 * u, 8) + st(z, g, cx + r * .94, cy - r * .85, 1.3 * u, 0) + st(a, g, cx + r * .98, cy + r * .83, u, 16)
        s = f'<svg class=a style="left:0;top:0" width={w} height={h}>{sk}</svg>'
        self.page(name, w, h, body + s, "#fff", scale); self.page(name + "_b", w, h, body, "#fff"); self.page(name + "_s", w, h, s)

    # ---------- 가사/글 카드 (1080x1350) ----------
    def cards(self):
        for i, c in enumerate(self.c.get("cards", [])):
            bg, fg, g = THEMES[c["theme"]]; n = c["text"].count("\n") + 1; tx = 130 + n * 72; ph = 1350 - tx; top = c.get("text_pos", "bottom") == "top"
            photo(c, 2160, ph * 2, f"{self.t}/c{i}.jpg")
            self.page(f"card{i}", 1080, 1350, f'<img class=a src=c{i}.jpg style="left:0;top:{tx if top else 0}px;width:1080px;height:{ph}px"><div class=a style="left:0;top:{tx - 18 if top else ph}px;width:1080px;height:18px;{ging(g)};background-size:18px 18px"></div><div class=a style="left:76px;top:{(0 if top else ph) + 62}px;color:{fg};font-size:43px;line-height:72px;font-weight:700;letter-spacing:-1.5px;white-space:pre">{c["text"]}</div>', bg, 2)

    # ---------- 영상 화면 ----------
    def geo(self, i, s):
        if self.wide:
            if s.get("wide_photo"): return 780, 150, 1060, 780, 90, 0, 630, 960
            return (980, 60, 860, 960, 120, 0, 780, 960) if i % 2 == 0 else (80, 60, 860, 960, 1040, 0, 780, 960)
        return (50, 130, 980, 800, 120, 1035, 840, 290) if s.get("wide_photo") else (90, 70, 900, 930, 120, 1035, 840, 290)

    def frames(self, kind):
        self.wide = kind == "wide"; self.W, self.H = W, H = (1920, 1080) if self.wide else (1080, 1350)
        v = self.c["video"]; self.sc = v["scenes"]; self.ln = v["lines"]; self.end = v["end"]
        svg = lambda b: f'<svg class=a style="left:0;top:0" width={W} height={H}>{b}</svg>'
        for i, s in enumerate(self.sc):
            bg, fg, g = THEMES[s["theme"]]
            if s.get("collage"):
                P = [(70, 70, -4), (1500, 60, 4), (300, 560, 3), (1290, 560, -3)] if self.wide else [(110, 70, -4), (620, 70, 4), (110, 850, 3), (620, 850, -3)]
                b = ""
                for j, (it, (x, y, r)) in enumerate(zip(s["collage"], P)):
                    photo(it, 644, 760, f"{self.t}/e{j}.jpg")
                    b += f'<div class=a style="left:{x}px;top:{y}px;width:350px;height:430px;background:#fff;padding:14px;transform:rotate({r}deg);box-shadow:0 10px 24px #0002"><img src=e{j}.jpg style="width:322px;height:380px"></div>'
                a, z = s.get("stickers", ["berry", "daisy"])
                b += svg(st(a, g, 590, 170, 1.1, -14) + st(z, g, 1340, 150, 1, 0) + st("paw", g + "66", 900, 900, 1.1, -12) + st("paw", g + "66", 1050, 850, 1.1, 14)) if self.wide else svg(st(a, g, 540, 120, .95, -10) + st(z, g, 140, 690, 1, 0) + st(z, g, 940, 690, 1, 10))
                self.page(f"b{i}", W, H, b, bg); continue
            x, y, w, h, *_ = self.geo(i, s); a, z = s.get("stickers", ["paw", "daisy"]); left = self.wide and x < 700
            photo(s, w * 2, h * 2, f"{self.t}/p{i}.jpg")
            tx = self.geo(i, s)[4]
            paws = "".join(st("paw", g + "38", tx + 60 + j * 105, 960 + (-22 if j % 2 else 22), .62, 78) for j in range(6)) if self.wide else "".join(st("paw", g + "38", px, py, .6, r) for px, py, r in ((60, 1290, 60), (112, 1240, 60), (968, 1290, 40), (1020, 1240, 40)))
            self.page(f"b{i}", W, H, f'<div class=a style="left:{x - 26}px;top:{y - 26}px;width:{w + 52}px;height:{h + 52}px;{ging(g)}"></div><div class=a style="left:{x - 8}px;top:{y - 8}px;width:{w + 16}px;height:{h + 16}px;background:#fff"></div>' + svg(paws), bg)
            ex = x + w - 10 if left else x + (4 if self.wide else 40)
            self.page(f"s{i}", W, H, svg(st(a, g, ex, y + h - 90, 1.3, -12) + st(z, g, ex + (-95 if left else 95), y + h - 2, .88, 12)))
        for j, (t, text) in enumerate(self.ln):
            k = self.scene_at(t); s = self.sc[k]; fg = THEMES[s["theme"]][1]
            if s.get("collage"): x, y, w, h = (560, 230, 800, 420) if self.wide else (120, 520, 840, 310)
            else: x, y, w, h = self.geo(k, s)[4:]
            fs = (100 if self.wide else 92) if s.get("collage") else (64 if s.get("wide_photo") else 78) if self.wide else 68
            al = "center" if s.get("collage") or not self.wide else "left"
            cr = f'<div style="font-size:35px;margin-top:20px">{self.c.get("credit", "")}</div>' if s.get("collage") else ""
            self.page(f"t{j}", W, H, f'<div class=a style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;display:flex;flex-direction:column;justify-content:center;text-align:{al};color:{fg}"><div style="font-size:{fs}px;line-height:1.36;font-weight:800;letter-spacing:-3px;text-wrap:balance;white-space:pre-line">{text}</div>{cr}</div>')
        self.cover("vc", W, H)

    def scene_at(self, t): return max(i for i, s in enumerate(self.sc) if s["start"] <= t + 1e-6)

    def sheet(self, kind):
        """장면마다 첫 가사를 합성해서 한 장으로 (영상 만들기 전 확인용)"""
        ims = [Image.open(f"{self.t}/vc.png").convert("RGB")]
        for i, s in enumerate(self.sc):
            im = Image.open(f"{self.t}/b{i}.png").convert("RGBA")
            if not s.get("collage"):
                x, y, w, h, *_ = self.geo(i, s); im.paste(Image.open(f"{self.t}/p{i}.jpg").resize((w, h)), (x, y)); im.alpha_composite(Image.open(f"{self.t}/s{i}.png").convert("RGBA"))
            j = next((j for j, l in enumerate(self.ln) if self.scene_at(l[0]) == i), None)
            if j is not None: im.alpha_composite(Image.open(f"{self.t}/t{j}.png").convert("RGBA"))
            ims.append(im.convert("RGB"))
        w = 480; h = round(w * self.H / self.W); n = 4; sh = Image.new("RGB", (w * n, h * math.ceil(len(ims) / n)), "white")
        for q, im in enumerate(ims): sh.paste(im.resize((w, h)), (q % n * w, q // n * h))
        sh.save(f"{self.out}/sheet_{kind}.jpg", quality=88)

    # ---------- 영상 ----------
    def segment(self, i):
        s = self.sc[i]; a = s["start"]; last = i == len(self.sc) - 1; b = self.end if last else self.sc[i + 1]["start"]
        d = b - a + (0 if last else FADE); n = round(d * 30); inp = lambda f: ["-loop", "1", "-framerate", "30", "-t", str(d), "-i", f"{self.t}/{f}.png"]
        cmd = ["ffmpeg", "-v", "error", "-y"] + inp(f"b{i}"); f = ""; cur = "0:v"; k = 1
        if not s.get("collage"):
            x, y, w, h, *_ = self.geo(i, s); z = f"1+0.09*on/{n}" if i % 2 == 0 else f"1.09-0.09*on/{n}"
            cmd += ["-i", f"{self.t}/p{i}.jpg"] + inp(f"s{i}"); k = 3
            f += f"[1:v]zoompan=z='{z}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)*0.4':d={n}:s={w}x{h}:fps=30[p];[0:v][p]overlay={x}:{y}[m];[m][2:v]overlay=0:'7*sin(2*PI*t/3.2)'[o];"; cur = "o"
        L = [j for j, l in enumerate(self.ln) if self.scene_at(l[0]) == i]
        for q, j in enumerate(L):
            on = self.ln[j][0] - a; off = self.ln[j + 1][0] - a if q < len(L) - 1 else d + 1
            fi = f",fade=in:st={on}:d=0.3:alpha=1" if on > 0 else ""; fo = f",fade=out:st={off - .25}:d=0.25:alpha=1" if off <= d else ""
            cmd += inp(f"t{j}"); f += f"[{k}:v]format=rgba{fi}{fo}[t{q}];[{cur}][t{q}]overlay=0:0:enable='between(t,{on},{off})'[c{q}];"; cur = f"c{q}"; k += 1
        subprocess.run(cmd + ["-filter_complex", f + f"[{cur}]format=yuv420p[v]", "-map", "[v]", "-frames:v", str(n), "-threads", "1", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "12", f"{self.t}/g{i}.mp4"], check=True)

    def video(self, kind):
        self.frames(kind); self.shoot(); t = self.t
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-t", str(COVER + FADE), "-i", f"{t}/vc_b.png", "-loop", "1", "-framerate", "30", "-t", str(COVER + FADE), "-i", f"{t}/vc_s.png", "-filter_complex", "[0][1]overlay=0:'8*sin(2*PI*t/3)',format=yuv420p", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "12", f"{t}/gc.mp4"], check=True)
        with ThreadPoolExecutor(os.cpu_count() or 2) as ex: list(ex.map(self.segment, range(len(self.sc))))
        cmd = ["ffmpeg", "-v", "error", "-y", "-i", f"{t}/gc.mp4"]; f = ""; cur = "0:v"
        for i, s in enumerate(self.sc):
            cmd += ["-i", f"{t}/g{i}.mp4"]; f += f"[{cur}][{i + 1}:v]xfade=transition=fade:duration={FADE}:offset={s['start'] + COVER},format=yuv420p[x{i}];"; cur = f"x{i}"
        T = self.end + COVER; out = f"{self.out}/{self.c['name']}_{kind}.mp4"
        # yuv420p + High 프로필이 아니면(4:4:4) 윈도우 미디어 플레이어가 못 연다
        f += f"[{cur}]fade=t=out:st={T - 1.5}:d=1.4,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v];[{len(self.sc) + 1}:a]afade=t=out:st={self.end - 2}:d=1.8,adelay={int(COVER * 1000)}:all=1[a]"
        subprocess.run(cmd + ["-i", self.c["video"]["audio"], "-filter_complex", f, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-profile:v", "high", "-level", "4.1", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-t", str(T), "-map_metadata", "-1", "-movflags", "+faststart", out], check=True)
        info = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=pix_fmt,profile,width,height,duration", "-of", "csv=p=0", out], capture_output=True, text=True, check=True).stdout.strip()
        assert "yuv420p" in info, info
        print("ok", out, info)

    def images(self):
        self.cards(); self.cover("cover_wide", 1920, 1080); self.cover("cover_feed", 1080, 1350); self.shoot()
        jpg = lambda a, b: Image.open(f"{self.t}/{a}.png").convert("RGB").save(f"{self.out}/{b}.jpg", quality=93)
        jpg("cover_wide", "0_표지_블로그"); jpg("cover_feed", "0_표지_인스타")
        for i, c in enumerate(self.c.get("cards", [])): jpg(f"card{i}", f"{i + 1}_{c['name']}")
        if "video" in self.c:
            for k in ("wide", "feed"): self.frames(k); self.shoot(); self.sheet(k)
        print("ok", self.out)

if __name__ == "__main__":
    m = Maker(sys.argv[1])
    if sys.argv[2] == "images": m.images()
    else:
        for k in sys.argv[3:] or ["wide"]: m.video(k)
