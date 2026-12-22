# 블로그용 세로 긴 이미지 렌더러 (속도감·직선 스타일)
import re
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter

W = 1080
BG = (243, 242, 238)
INK = (18, 18, 20)
ACC = (255, 76, 20)      # 레이싱 오렌지
GRAY = (120, 120, 118)
import os
SC = os.environ.get("BLOG_SRC", ".") + "/"  # 원본 사진(dl*/)과 피드 컷(out/)이 있는 작업 폴더

def F(name, size):
    if name.startswith("Inter"):
        return ImageFont.truetype(f"/usr/share/fonts/opentype/inter/{name}.otf", size)
    return ImageFont.truetype(f"/usr/share/fonts/truetype/nanum/{name}.ttf", size)

def grade(im):
    im = im.convert("RGB")
    r, g, b = im.split()
    r = r.point(lambda v: min(255, v * 1.03 + 2)); b = b.point(lambda v: v * 0.97)
    im = Image.merge("RGB", (r, g, b)).point(lambda v: int(v + max(0, 40 - v) * 0.35))
    return ImageEnhance.Color(im).enhance(1.05)

def load(spec):
    path, crop = (spec, None) if isinstance(spec, str) else spec
    im = Image.open(SC + path)
    if crop:
        w, h = im.size
        im = im.crop((int(crop[0] * w), int(crop[1] * h), int(crop[2] * w), int(crop[3] * h)))
    return grade(im) if not path.startswith("out/") else im.convert("RGB")

def slant_text(text, font, fill, shear=0.2, pad=40):
    """기울인(이탤릭 느낌) 텍스트 레이어"""
    d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    bb = d0.textbbox((0, 0), text, font=font)
    w, h = bb[2] - bb[0] + pad * 2, bb[3] - bb[1] + pad * 2
    lay = Image.new("RGBA", (w, h))
    ImageDraw.Draw(lay).text((pad - bb[0], pad - bb[1]), text, font=font, fill=fill)
    lay = lay.transform((w + int(h * shear), h), Image.AFFINE, (1, shear, -h * shear, 0, 1, 0), Image.BICUBIC)
    return lay.crop(lay.getbbox())

def parallelogram(d, x, y, w, h, fill, k=None):
    k = h * 0.35 if k is None else k
    d.polygon([(x + k, y), (x + w + k, y), (x + w, y + h), (x, y + h)], fill=fill)

def draw_mixed(d, xy, text, kof, latf, fill):
    """한글은 나눔, 그 밖의 글자(é, ñ 등)는 Inter로 그리기"""
    x, y = xy
    for ch in text:
        f = kof if ("\uac00" <= ch <= "\ud7a3" or ch in "·") else latf
        d.text((x, y + (2 if f is latf else 0)), ch, font=f, fill=fill)
        x += d.textlength(ch, font=f)

class Page:
    def __init__(self):
        self.im = Image.new("RGB", (W, 30000), BG)
        self.d = ImageDraw.Draw(self.im)
        self.y = 0

    def paste(self, lay, x, y):
        self.im.paste(lay, (int(x), int(y)), lay)

    # ---------- 헤더 ----------
    def header(self, no, title_lines, sub, date):
        H = 640
        d = self.d
        d.rectangle((0, 0, W, H), fill=INK)
        # 속도선
        for i, (x, col, wd) in enumerate([(560, (60, 60, 64), 3), (640, ACC, 10), (690, (60, 60, 64), 3), (760, (45, 45, 48), 26), (880, ACC, 4), (930, (60, 60, 64), 2), (1010, (45, 45, 48), 40)]):
            d.line((x + 380, -10, x - 40, H + 10), fill=col, width=wd)
        # 위 태그
        parallelogram(d, 70, 90, 300, 46, ACC)
        t = slant_text(f"ONESHOT BIKE  ·  {no}", F("InterDisplay-BlackItalic", 22), (255, 255, 255), 0)
        self.paste(t, 70 + 30, 90 + (46 - t.height) / 2)
        y = 190
        for ln in title_lines:
            t = slant_text(ln, F("NanumSquareEB", 82), (255, 255, 255), 0.18)
            self.paste(t, 66, y); y += t.height + 22
        y += 14
        t = slant_text(sub, F("InterDisplay-ExtraBoldItalic", 30), ACC, 0)
        self.paste(t, 72, y); y += t.height + 26
        d.line((72, y, 72 + 120, y), fill=(255, 255, 255), width=3)
        t = slant_text(date, F("InterDisplay-MediumItalic", 22), (190, 190, 190), 0)
        self.paste(t, 72 + 140, y - t.height / 2 - 2)
        # 아래 사선 컷
        d.polygon([(0, H), (W, H - 70), (W, H + 2), (0, H + 2)], fill=BG)
        d.rectangle((0, H + 2, W, H + 40), fill=BG)
        d.line((0, H, W, H - 70), fill=ACC, width=6)
        self.y = H + 70

    # ---------- 본문 텍스트 (**강조**) ----------
    def text(self, lines, size=31, gap=20, color=INK):
        fn, fb = F("NanumBarunGothic", size), F("NanumSquareEB", size + 1)
        for ln in lines:
            if ln == "":
                self.y += size; continue
            segs = [(s, i % 2 == 1) for i, s in enumerate(re.split(r"\*\*", ln)) if s]
            tw = sum(self.d.textlength(s, font=fb if b else fn) for s, b in segs)
            x = (W - tw) / 2
            for s, b in segs:
                f = fb if b else fn
                if b:
                    l = self.d.textlength(s, font=f)
                    self.d.rectangle((x - 2, self.y + size * 0.55, x + l + 2, self.y + size * 1.05), fill=(255, 205, 175))
                self.d.text((x, self.y), s, font=f, fill=(ACC if b else color))
                x += self.d.textlength(s, font=f)
            self.y += size + gap
        self.y += 10

    # ---------- 섹션 라벨 ----------
    def label(self, num, title):
        h = 64
        t = slant_text(title, F("NanumSquareEB", 30), (255, 255, 255), 0.18)
        n = slant_text(num, F("InterDisplay-BlackItalic", 34), INK, 0)
        nw = n.width + 44
        tw = t.width + 60
        total = nw + tw
        x = (W - total) / 2
        parallelogram(self.d, x, self.y, nw, h, ACC, 22)
        self.paste(n, x + 22 + (nw - n.width) / 2 - 8, self.y + (h - n.height) / 2)
        parallelogram(self.d, x + nw + 6, self.y, tw, h, INK, 22)
        self.paste(t, x + nw + 6 + 30 + 4, self.y + (h - t.height) / 2)
        # 양옆 속도선
        for k, ww in ((0, 3), (14, 1)):
            self.d.line((60, self.y + h / 2 - 7 + k, x - 20, self.y + h / 2 - 7 + k), fill=GRAY if k else INK, width=ww)
            self.d.line((x + total + 40, self.y + h / 2 - 7 + k, W - 60, self.y + h / 2 - 7 + k), fill=GRAY if k else INK, width=ww)
        self.y += h + 40

    # ---------- 사진 ----------
    def photos(self, specs, maxh=1100):
        ims = [load(s) for s in specs]
        gap, side = 26, 70
        avail = W - side * 2 - gap * (len(ims) - 1)
        # 같은 높이로 맞추기
        hh = avail / sum(i.width / i.height for i in ims)
        hh = min(hh, maxh)
        ws = [int(i.width / i.height * hh) for i in ims]
        x = (W - (sum(ws) + gap * (len(ims) - 1))) / 2
        for i, w in zip(ims, ws):
            p = i.resize((w, int(hh)), Image.LANCZOS)
            self.d.rectangle((x + 14, self.y + 14, x + w + 14, self.y + hh + 14), fill=ACC)
            self.im.paste(p, (int(x), int(self.y)))
            self.d.rectangle((x, self.y, x + w, self.y + hh), outline=INK, width=3)
            x += w + gap
        self.y += hh + 60

    # ---------- 구분선 ----------
    def divider(self):
        cy = self.y + 20
        self.d.line((120, cy, W / 2 - 70, cy), fill=INK, width=2)
        self.d.line((W / 2 + 70, cy, W - 120, cy), fill=INK, width=2)
        for i in range(3):
            x = W / 2 - 36 + i * 26
            self.d.polygon([(x + 12, cy - 14), (x + 22, cy - 14), (x + 10, cy + 14), (x, cy + 14)], fill=ACC if i == 1 else INK)
        self.y += 90

    # ---------- 푸터 ----------
    def footer(self, msg_lines, sources, tags):
        self.y += 10
        top = self.y
        d = self.d
        fn = F("NanumBarunGothic", 25)
        fm = F("NanumBarunGothic", 21)
        # 긴 출처·태그는 폭에 맞게 줄바꿈
        def wrap(text, font, width=W - 220):
            out, cur = [], ""
            for w in text.split(" "):
                t = (cur + " " + w) if cur else w
                if cur and d.textlength(t, font=font) > width:
                    out.append(cur); cur = "    " + w if font is fm else w
                else:
                    cur = t
            return out + [cur]
        sources = [ln for s in sources for ln in wrap(s, fm)]
        ftag = F("NanumBarunGothic", 22)
        tag_lines = wrap(tags, ftag)
        # 높이 계산
        h = 80 + len(msg_lines) * 46 + 60 + 40 + len(sources) * 34 + 50 + len(tag_lines) * 34 - 30
        d.rectangle((50, top, W - 50, top + h), fill=INK)
        d.polygon([(W - 50 - 220, top), (W - 50, top), (W - 50, top + 90)], fill=ACC)
        y = top + 60
        for ln in msg_lines:
            segs = [(s, i % 2 == 1) for i, s in enumerate(re.split(r"\*\*", ln)) if s]
            fb = F("NanumSquareEB", 30); fr = F("NanumBarunGothic", 29)
            tw = sum(d.textlength(s, font=fb if b else fr) for s, b in segs)
            x = (W - tw) / 2
            for s, b in segs:
                f = fb if b else fr
                d.text((x, y), s, font=f, fill=ACC if b else (255, 255, 255)); x += d.textlength(s, font=f)
            y += 46
        y += 30
        d.line((110, y, W - 110, y), fill=(70, 70, 72), width=2); y += 30
        t = slant_text("PHOTO SOURCE  /  WIKIMEDIA COMMONS", F("InterDisplay-ExtraBoldItalic", 20), ACC, 0)
        self.paste(t, 110, y); y += 44
        for s in sources:
            draw_mixed(d, (110, y), s, fm, F("Inter-Regular", 20), (210, 210, 210)); y += 34
        y += 30
        for ln in tag_lines:
            d.text((110, y), ln, font=ftag, fill=(150, 150, 150)); y += 34
        self.y = top + h + 50
        # 맨 아래 브랜드 줄
        t = slant_text("ONESHOT_BIKE  —  RIDE FAST, READ SLOW", F("InterDisplay-BlackItalic", 22), INK, 0)
        self.paste(t, (W - t.width) / 2, self.y); self.y += t.height + 60

    def save(self, path):
        self.im.crop((0, 0, W, int(self.y))).save(path, quality=90)
